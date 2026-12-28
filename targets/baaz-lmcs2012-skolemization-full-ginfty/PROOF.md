# Extended Skolemization for Full First-Order Gödel Logic $\mathbf{G}_\infty^\triangle$ (and $\mathbf{G}_\infty$)

**Target:** `targets/baaz-lmcs2012-skolemization-full-ginfty/`  
**Primary Source:** M. Baaz, A. Ciabattoni, and C. G. Fermüller, *Theorem Proving for Prenex Gödel Logic with $\triangle$: Checking Validity and Unsatisfiability*, Logical Methods in Computer Science **8**(1:20), 2012, pp. 1–23 (`doi:10.2168/LMCS-8(1:20)2012`, `arXiv:1202.6352v2`, §5, p. 21).  
**Open Problem Quoted Verbatim (§5, p. 21):**
> "Unfortunately, efficient proof search methods for unrestricted first-order $\mathbf{G}^\triangle_\infty$ seem, at least currently, to be out of reach. In particular, Skolemization for full $\mathbf{G}^\triangle_\infty$, even without $\triangle$, is an open problem."

**Owner:** `scout-3` (reassigned from parked `scout-1` per triage `#400`).

---

## 1. Main Results (Summary and Scope)

We construct a polynomial-time, extended Skolemization transformation for **full (arbitrary non-prenex) first-order $\mathbf{G}_\infty^\triangle$**, and hence (since $\mathbf{G}_\infty^\triangle$ is a conservative extension of $\mathbf{G}_\infty$) for all of full first-order $\mathbf{G}_\infty$.

In exact analogy with Baaz–Ciabattoni–Fermüller's prenex extended Skolemization $\mathrm{SKO}_q$ and definitional order-clause translation (Definitions `def:SKO`, `def:ex_chain`, `def:defc`, and Theorem `th:main` of *LMCS* 2012), our transformation introduces fresh Tseitin predicate symbols $p_B$ (for subformula occurrences $B$) and fresh Skolem function symbols $f_{B,i}$, and maps any closed $\mathbf{G}_\infty^\triangle$-sentence $\Phi$ (with $n$ subformula occurrences) to $O(n^2)$ purely universal crisp order clauses of length $\le 2$ (a fortiori $\le 3$) and total symbol size $O(n^3)$:

- **Theorem 1 (1-Satisfiability of Full $\mathbf{G}_\infty^\triangle$):** $\Phi$ is 1-satisfiable in $\mathbf{G}_\infty^\triangle$ $\iff$ the purely universal $\mathbf{G}_\infty^\triangle$-sentence $\Psi_{\mathrm{sat}}(\Phi) := \bigwedge_{C \in \mathrm{Sk}_{\mathrm{sat}}(\Phi)} \forall \bar{u}_C\, F_C(\bar{u}_C)$ is 1-satisfiable in $\mathbf{G}_\infty^\triangle$ $\iff$ the order-clause set $\mathrm{Sk}_{\mathrm{sat}}(\Phi)$ is $\mathrm{DTOE}$-satisfiable (equivalently, $\mathrm{MC}^*(\mathrm{Sk}_{\mathrm{sat}}(\Phi) \cup \mathrm{EE}_f \cup \mathrm{EP} \cup \mathrm{DO})$ does not contain the empty clause $\{\}$, by Theorem `th:MC` of *LMCS* 2012).
- **Theorem 2 (Validity of Full $\mathbf{G}_\infty^\triangle$):** Replacing the root clause $\{\top \le p_\Phi\}$ by $\{p_\Phi < \top\}$ yields $\mathrm{Sk}_{\mathrm{sat}}^-(\Phi)$. Then $\Phi$ is valid in $\mathbf{G}_\infty^\triangle$ $\iff$ the purely existential ($\Sigma_1$, $\forall$-free) $\mathbf{G}_\infty^\triangle$-sentence $\mathrm{Sk}_{\mathrm{val}}(\Phi) := \exists \bar{u}_1 \cdots \exists \bar{u}_M\, \bigvee_{j=1}^M \neg F_{C_j}(\bar{u}_j)$ is valid in $\mathbf{G}_\infty^\triangle$ $\iff$ $\mathrm{Sk}_{\mathrm{sat}}^-(\Phi)$ is $\mathrm{DTOE}$-unsatisfiable (equivalently, $\mathrm{MC}^*(\mathrm{Sk}_{\mathrm{sat}}^-(\Phi) \cup \mathrm{EE}_f \cup \mathrm{EP} \cup \mathrm{DO})$ contains $\{\}$).
- **Corollary 3 (Full $\mathbf{G}_\infty$ without $\triangle$):** Every $\mathbf{G}_\infty$-sentence $\Phi$ is a $\triangle$-free $\mathbf{G}_\infty^\triangle$-sentence with identical semantics over $[0,1]$, so Theorems 1 and 2 apply directly to full $\mathbf{G}_\infty$. (In particular, both 1-unsatisfiability and validity of full $\mathbf{G}_\infty^\triangle$ and full $\mathbf{G}_\infty$ are reduced directly to ordered chaining resolution without quantified atoms.)

### Explicit Scope Boundaries and Non-Claims

1. **$\triangle$ in the output:** Like Baaz–Ciabattoni–Fermüller's prenex $\mathrm{SKO}_q$ (which uses $\sqsubseteq$ and $\prec$, definable via $\triangle$, plus a fresh predicate $q$), our output order clauses use $\le$ and $<$ (equivalently, in $\mathbf{G}_\infty^\triangle$-syntax, $s \sqsubseteq t := \triangle(s \to t)$ and $s \prec t := \neg\triangle(t \to s)$), fresh Tseitin predicates $p_B$, and fresh Skolem functions $f_{B,i}$. We do **not** claim a $\triangle$-free output formula inside pure $\mathbf{G}_\infty$, nor a Skolemization that avoids introducing fresh predicate symbols.
2. **Global, non-countermodel-preserving transformation:** Consistent with `notes/scout-1-attempt-2026-12-26.md` (which proves that local and countermodel-preserving validity-Skolemization into $\mathrm{NegOnly}_\forall$ is impossible for full $\mathbf{G}_\infty^\triangle$), our Skolem clauses are global (pairing each quantifier $B$ with every subformula $E \in \mathrm{AQ}(\Phi)$) and our soundness proof constructs a *re-embedded* model via downward Löwenheim–Skolem and a gap-collapsing Cantor embedding rather than keeping the original truth values fixed.
3. **De-Skolemization / proof reconstruction:** We do not establish polynomial or elementary de-Skolemization (translating resolution proofs back into Hilbert/sequent proofs of $\Phi$ in $\mathbf{G}_\infty^\triangle$ or $\mathbf{G}_\infty$).
4. **Relationship to prior work:**
   - Guller (*IJCCI* 2014/2015, *SCI* 620, 2016; *ACM TOCL* 19(3), Art. 18, 2018, `doi:10.1145/3218817`) proved recursive enumerability of 1-unsatisfiable formulas of full $\mathbf{G}_\infty$ (and with truth constants and $\triangle$) by translating to order clauses with *quantified atoms* $Qx\, p(t_0, \dots, t_n)$ and extending hyperresolution — i.e., **without** eliminating quantifiers via Skolemization.
   - Aguilera and Baaz (*Soft Computing* 2017, Problem 3) state "Develop a suitable Skolemization for $\mathbf{G}_{[0,1]}$" as open; Baaz–Gamsakhurdia–Iemhoff–Jalali (`arXiv:2501.15507v1`, Jan 2025) handle $\mathsf{QFS}$ and finite-valued $\mathsf{CD}_5$, leaving full $\mathbf{G}_\infty^\triangle$ open.
5. Not externally peer-reviewed and not formalized in Lean 4.

---

## 2. Preliminaries and Notation

Fix a first-order signature $\mathcal{L}$ (function symbols including constants, and predicate symbols of arity $\ge 0$). A $\mathbf{G}_\infty^\triangle$-interpretation is a pair $\mathcal{I} = (D, v)$ with nonempty domain $D$, function interpretations $v(g) : D^{\mathrm{ar}(g)} \to D$, and predicate interpretations $v(q) : D^{\mathrm{ar}(q)} \to [0,1]$. Truth values $\|\cdot\|_{\mathcal{I},\sigma} \in [0,1]$ are defined as in §2 of *LMCS* 2012:
$$\|\bot\| = 0,\quad \|\top\| = 1,\quad \|A \land B\| = \min(\|A\|,\|B\|),\quad \|A \lor B\| = \max(\|A\|,\|B\|),$$
$$\|A \to B\| = \begin{cases} 1 & \text{if } \|A\| \le \|B\|,\\ \|B\| & \text{otherwise}, \end{cases}\quad \|\triangle A\| = \begin{cases} 1 & \text{if } \|A\| = 1,\\ 0 & \text{otherwise}, \end{cases}$$
$$\|\forall x\, A\| = \inf_{d \in D} \|A\|_{\mathcal{I},\sigma[d/x]},\qquad \|\exists x\, A\| = \sup_{d \in D} \|A\|_{\mathcal{I},\sigma[d/x]}.$$
We treat $\neg A$ as syntactic sugar for $A \to \bot$. Notice the crisp order abbreviations in $\mathbf{G}_\infty^\triangle$:
$$s \sqsubseteq t := \triangle(s \to t) \in \{0,1\}, \qquad s \prec t := \neg\triangle(t \to s) \in \{0,1\},$$
satisfying $\|s \sqsubseteq t\| = 1 \iff \|s\| \le \|t\|$ and $\|s \prec t\| = 1 \iff \|s\| < \|t\|$. Note also their exact crisp negations in $\mathbf{G}_\infty^\triangle$:
$$\neg(s \sqsubseteq t) \equiv (t \prec s), \qquad \neg(s \prec t) \equiv (t \sqsubseteq s).$$

As in §4 of *LMCS* 2012, an **order literal** is $s \le t$ or $s < t$, and an **order clause** is a finite disjunction (set) $\{L_1, \dots, L_r\}$ of order literals with all variables implicitly universally quantified. A **$\mathrm{DTOE}$-model** is a classical single-sorted structure $\mathcal{O} = (U, <, \le, \bot, \top, \dots)$ in which $<$ is a strict dense total order on $U$, $\le$ is its reflexive closure, $\bot < \top$, $\bot \le u \le \top$ for all $u \in U$, and every function symbol of the order-clause signature (including predicate symbols of $\Phi$, fresh Tseitin predicates $p_B$, and Skolem functions $f_{B,i}$) is interpreted as a total function $U^r \to U$. (Hence the congruence clauses $\mathrm{EE}_f$ and endpoint clauses $\mathrm{EP} = \{\{\bot \le y\}, \{y \le \top\}, \{\bot < \top\}\}$ hold automatically in every $\mathrm{DTOE}$-model, and the density clauses $\mathrm{DO}$ hold by choosing a witnessing midpoint function $d(x,y)$ whenever $x < y$.)

*Open formulas:* If a formula $\Phi$ has free variables $\bar{w}$, then $\Phi$ is 1-satisfiable iff its existential closure $\exists \bar{w}\, \Phi$ is 1-satisfiable, and $\Phi$ is valid iff its universal closure $\forall \bar{w}\, \Phi$ is valid. Hence we assume without loss of generality that $\Phi$ is a closed sentence.

---

## 3. Construction of $\mathrm{Sk}_{\mathrm{sat}}(\Phi)$, $\mathrm{Sk}_{\mathrm{sat}}^-(\Phi)$, and $\mathrm{Sk}_{\mathrm{val}}(\Phi)$

Let $\Phi$ be a closed $\mathbf{G}_\infty^\triangle$-sentence (first $\alpha$-converted so distinct quantifier occurrences bind distinct variables, and with $\neg A$ expanded to $A \to \bot$). Let $\mathrm{sub}(\Phi)$ be the set of all **subformula occurrences** (AST nodes) of $\Phi$, with $n := |\mathrm{sub}(\Phi)|$. For each $B \in \mathrm{sub}(\Phi)$, let $\bar{y}_B$ be the tuple of distinct free variables of $B$ in a fixed canonical order, and introduce a fresh predicate symbol $p_B$ of arity $|\bar{y}_B|$. (In the order-clause signature, $p_B$ is treated as a function symbol of arity $|\bar{y}_B|$, with $\bot, \top$ as distinguished constant symbols.)

Define the set of **value-generating occurrences**:
$$\mathrm{AQ}(\Phi) := \{E \in \mathrm{sub}(\Phi) \mid E \text{ is atomic (not }\bot,\top\text{) or of the form }\exists x\, C\text{ or }\forall x\, C\}.$$

For each $B \in \mathrm{sub}(\Phi)$, emit the local order-clause set $\mathrm{cl}(B)$:

1. **Constants:**
   - $B = \bot$: $\{\{p_B \le \bot\}\}$.
   - $B = \top$: $\{\{\top \le p_B\}\}$.
2. **Atomic formula $B = q(t_1, \dots, t_m)$** (not $\bot, \top$):
   $$\{\{p_B(\bar{y}_B) \le q(t_1, \dots, t_m)\},\ \{q(t_1, \dots, t_m) \le p_B(\bar{y}_B)\}\}.$$
3. **Conjunction $B = C \land D$:**
   $$\{\{p_B(\bar{y}_B) \le p_C(\bar{y}_C)\},\ \{p_B(\bar{y}_B) \le p_D(\bar{y}_D)\},\ \{p_C(\bar{y}_C) \le p_B(\bar{y}_B),\ p_D(\bar{y}_D) \le p_B(\bar{y}_B)\}\}.$$
4. **Disjunction $B = C \lor D$:**
   $$\{\{p_C(\bar{y}_C) \le p_B(\bar{y}_B)\},\ \{p_D(\bar{y}_D) \le p_B(\bar{y}_B)\},\ \{p_B(\bar{y}_B) \le p_C(\bar{y}_C),\ p_B(\bar{y}_B) \le p_D(\bar{y}_D)\}\}.$$
5. **Implication $B = C \to D$:**
   $$\{\{p_C(\bar{y}_C) \le p_D(\bar{y}_D),\ p_B(\bar{y}_B) \le p_D(\bar{y}_D)\},\ \{\top \le p_B(\bar{y}_B),\ p_D(\bar{y}_D) < p_C(\bar{y}_C)\},\ \{p_D(\bar{y}_D) \le p_B(\bar{y}_B)\}\}.$$
   *(This is equivalent in any total order with top $\top$ to Definition `def:defc` of *LMCS* 2012, omitting the redundant clause $\{\top \le p_B, p_B \le p_D\}$.)*
6. **Projection $B = \triangle C$:**
   $$\{\{p_B(\bar{y}_B) \le \bot,\ \top \le p_C(\bar{y}_C)\},\ \{\top \le p_B(\bar{y}_B),\ p_C(\bar{y}_C) < \top\}\}.$$
7. **Existential quantifier $B = \exists x\, C$:**
   - If $x \notin \mathrm{FV}(C)$ (vacuous): $\bar{y}_C = \bar{y}_B$, and emit $\{\{p_B(\bar{y}_B) \le p_C(\bar{y}_B)\},\ \{p_C(\bar{y}_B) \le p_B(\bar{y}_B)\}\}$.
   - If $x \in \mathrm{FV}(C)$: let $\mathcal{E}_\exists := \{\bot\} \cup \{p_E(\bar{z}_E) \mid E \in \mathrm{AQ}(\Phi)\}$, indexing elements as $e_0 = \bot$ (with $\bar{z}_0 = \emptyset$) and $e_1, \dots, e_k$ (with each $\bar{z}_i$ freshly renamed to be disjoint from $\bar{y}_B \cup \{x\}$). For each $i \in \{0, \dots, k\}$, introduce a fresh Skolem function symbol $f_{B,i}$ of arity $|\bar{y}_B| + |\bar{z}_i|$. Emit:
     - $\{p_C(\bar{y}_C) \le p_B(\bar{y}_B)\}$, and
     - for each $i \in \{0, \dots, k\}$:
       $$\{p_B(\bar{y}_B) \le e_i(\bar{z}_i),\quad e_i(\bar{z}_i) < p_C(\bar{y}_C[x \mapsto f_{B,i}(\bar{y}_B, \bar{z}_i)])\}.$$
8. **Universal quantifier $B = \forall x\, C$:**
   - If $x \notin \mathrm{FV}(C)$ (vacuous): emit $\{\{p_B(\bar{y}_B) \le p_C(\bar{y}_B)\},\ \{p_C(\bar{y}_B) \le p_B(\bar{y}_B)\}\}$.
   - If $x \in \mathrm{FV}(C)$: let $\mathcal{E}_\forall := \{\top\} \cup \{p_E(\bar{z}_E) \mid E \in \mathrm{AQ}(\Phi)\}$, indexing $e_0 = \top$ ($\bar{z}_0 = \emptyset$) and $e_1, \dots, e_k$ (with $\bar{z}_i$ fresh and disjoint from $\bar{y}_B \cup \{x\}$). Introduce fresh Skolem functions $f_{B,i}$ of arity $|\bar{y}_B| + |\bar{z}_i|$ and emit:
     - $\{p_B(\bar{y}_B) \le p_C(\bar{y}_C)\}$, and
     - for each $i \in \{0, \dots, k\}$:
       $$\{e_i(\bar{z}_i) \le p_B(\bar{y}_B),\quad p_C(\bar{y}_C[x \mapsto f_{B,i}(\bar{y}_B, \bar{z}_i)]) < e_i(\bar{z}_i)\}.$$

Finally, define:
$$\mathrm{Sk}_{\mathrm{sat}}(\Phi) := \{\{\top \le p_\Phi\}\} \cup \bigcup_{B \in \mathrm{sub}(\Phi)} \mathrm{cl}(B), \qquad \mathrm{Sk}_{\mathrm{sat}}^-(\Phi) := \{\{p_\Phi < \top\}\} \cup \bigcup_{B \in \mathrm{sub}(\Phi)} \mathrm{cl}(B).$$
(Note $p_\Phi$ is $0$-ary because $\Phi$ is closed.)

For each clause $C = \{L_1, \dots, L_r\}$ with free variables $\bar{u}_C$, let $F_C(\bar{u}_C)$ be the crisp $\mathbf{G}_\infty^\triangle$-formula translating $s \le t$ to $s \sqsubseteq t$, $s < t$ to $s \prec t$, and set union to $\lor$. Then define the purely universal sentence $\Psi_{\mathrm{sat}}(\Phi) := \bigwedge_{C \in \mathrm{Sk}_{\mathrm{sat}}(\Phi)} \forall \bar{u}_C\, F_C(\bar{u}_C)$ (and analogously $\Psi_{\mathrm{sat}}^-(\Phi)$), and — enumerating $\mathrm{Sk}_{\mathrm{sat}}^-(\Phi) = \{C_1, \dots, C_M\}$ with pairwise disjoint variable tuples $\bar{u}_1, \dots, \bar{u}_M$ — define the purely existential ($\Sigma_1$, $\forall$-free) sentence
$$\mathrm{Sk}_{\mathrm{val}}(\Phi) := \exists \bar{u}_1 \cdots \exists \bar{u}_M\, \bigvee_{j=1}^M \neg F_{C_j}(\bar{u}_j).$$
(Since $F_{C_j}$ is a disjunction of $\le 3$ crisp order literals, $\neg F_{C_j}$ is equivalent in $\mathbf{G}_\infty^\triangle$ to the conjunction of their crisp negations: $\neg(s \sqsubseteq t) \equiv t \prec s$ and $\neg(s \prec t) \equiv t \sqsubseteq s$.)

**Size bound:** Each non-quantifier occurrence contributes $\le 3$ clauses of length $\le 2$, and each quantifier occurrence contributes $\le 1 + (|\mathrm{AQ}(\Phi)| + 1) \le n + 2$ clauses of length $\le 2$. Hence $M = |\mathrm{Sk}_{\mathrm{sat}}(\Phi)| = |\mathrm{Sk}_{\mathrm{sat}}^-(\Phi)| \le 1 + 3n + n(n+2) = O(n^2)$. Every clause has length $\le 2$ (a fortiori $\le 3$); each atom has arity $\le n$ (and term size $\le |\Phi|$), so total symbol size is $O(n^3)$ (and polynomial in $|\Phi|$). The construction runs in polynomial time in $|\Phi|$.

---

## 4. Exact Correctness Lemmas

### Lemma 1 (Propositional Clauses)
In any total order $(L, <, \le, 0, 1)$ with minimum $0$ and maximum $1$, and any elements $a, b, c \in L$:
- $\mathrm{cl}(B)$ for $B = \bot$ holds iff $c = 0$; for $B = \top$ iff $c = 1$; for $B = q(\bar{t})$ iff $c = v(q)(\bar{t})$.
- $c \le a \land c \le b \land (a \le c \lor b \le c) \iff c = \min(a, b)$.
- $a \le c \land b \le c \land (c \le a \lor c \le b) \iff c = \max(a, b)$.
- $(a \le b \lor c \le b) \land (1 \le c \lor b < a) \land (b \le c) \iff c = (a \to b)$.
- $(c \le 0 \lor 1 \le a) \land (1 \le c \lor a < 1) \iff c = \triangle a$.

*Proof.* Immediate by case split on the total order. For $a \to b$: if $a \le b$, the second conjunct forces $1 \le c$, so $c = 1 = (a \to b)$, and the other two hold since $a \le b$ and $b \le 1$. If $b < a$, the first forces $c \le b$ and the third gives $b \le c$, so $c = b = (a \to b)$, and the second holds since $b < a$. For $\triangle a$: if $a = 1$, the second forces $c = 1$ and the first holds; if $a < 1$, the first forces $c = 0$ and the second holds. For $\min$: $c \le a \land c \le b \iff c \le \min(a,b)$, and in a total order $a \le c \lor b \le c \iff \min(a,b) \le c$. Dually for $\max$. $\square$

### Lemma 2 (Jump-Filling and Rational Embedding)
Let $(L, <_L)$ be a countable linear order with minimum $0$ and maximum $1$ such that $0 <_L 1$. A **jump** of $L$ is a pair $(x, y) \in L^2$ with $x <_L y$ such that no $z \in L$ satisfies $x <_L z <_L y$. Form $Q^*$ from the disjoint union of $L$ and one copy $I_{(x,y)} \cong (\mathbb{Q} \cap (0, 1), <)$ for each jump $(x, y)$ of $L$, ordered by keeping $<_L$ on $L$, keeping the standard order on each $I_{(x,y)}$, placing every $r \in I_{(x,y)}$ strictly between $x$ and $y$ (so $a <_{Q^*} r \iff a \le_L x$ and $r <_{Q^*} b \iff y \le_L b$ for all $a, b \in L$), and ordering $I_{(x_1,y_1)} <_{Q^*} I_{(x_2,y_2)}$ whenever $y_1 \le_L x_2$. Then:

1. $(Q^*, <_{Q^*})$ is a countable dense linear order with minimum $0$ and maximum $1$ ($0 <_{Q^*} 1$), and $Q^* \setminus \{0, 1\}$ is dense without endpoints.
2. There is an order isomorphism $\psi : (Q^*, <_{Q^*}) \xrightarrow{\sim} (\mathbb{Q} \cap [0, 1], <)$ with $\psi(0) = 0$ and $\psi(1) = 1$. Let $\varphi := \psi|_L : L \hookrightarrow [0, 1]$.
3. $\varphi$ is strictly increasing with $\varphi(0) = 0$ and $\varphi(1) = 1$, and commutes with $\min, \max, \to$, and $\triangle$.
4. For every nonempty subset $S \subseteq L$ and $u \in L$: if $u = \sup_L S$, then $\varphi(u) = \sup_{[0,1]} \varphi(S)$; if $u = \inf_L S$, then $\varphi(u) = \inf_{[0,1]} \varphi(S)$.

*Proof.*
(1) The set of jumps is a subset of $L \times L$, hence countable; each $I_{(x,y)}$ is countable, so $Q^*$ is countable. Transitivity/linearity follow directly from the definition (for distinct jumps $(x_1,y_1), (x_2,y_2)$ with $x_1 <_L x_2$, we must have $y_1 \le_L x_2$ since $(x_1,y_1)$ is a jump). Clearly $0 = \min Q^* <_{Q^*} 1 = \max Q^*$. To verify density, take any $p <_{Q^*} q$:
- if $p, q \in L$: either some $z \in L$ satisfies $p <_L z <_L q$, or $(p,q)$ is a jump and any $r \in I_{(p,q)}$ satisfies $p <_{Q^*} r <_{Q^*} q$;
- if $p, q \in I_{(x,y)}$: density of $\mathbb{Q} \cap (0, 1)$ gives a point strictly between them;
- if $p \in L, q \in I_{(x,y)}$: then $p \le_L x <_{Q^*} q$, and since $I_{(x,y)}$ has no minimum, some $r \in I_{(x,y)}$ satisfies $p \le_L x <_{Q^*} r <_{Q^*} q$;
- if $p \in I_{(x,y)}, q \in L$: symmetrically, some $r \in I_{(x,y)}$ satisfies $p <_{Q^*} r <_{Q^*} y \le_L q$;
- if $p \in I_{(x_1,y_1)}, q \in I_{(x_2,y_2)}$ with $(x_1,y_1) \neq (x_2,y_2)$: then $y_1 \le_L x_2$, so $p <_{Q^*} y_1 <_{Q^*} q$.
Finally, for any $q \in Q^* \setminus \{0, 1\}$, we have $0 <_{Q^*} q <_{Q^*} 1$, so density gives $r_1, r_2 \in Q^* \setminus \{0, 1\}$ with $r_1 <_{Q^*} q <_{Q^*} r_2$; thus $Q^* \setminus \{0, 1\}$ has no endpoints (and is nonempty since $0 <_{Q^*} 1$).

(2) By Cantor's back-and-forth theorem, every countable nonempty dense linear order without endpoints is order-isomorphic to $(\mathbb{Q} \cap (0, 1), <)$. Extending that isomorphism by $\psi(0) = 0$ and $\psi(1) = 1$ gives $\psi : (Q^*, <_{Q^*}) \xrightarrow{\sim} (\mathbb{Q} \cap [0, 1], <)$.

(3) Immediate from strict monotonicity of $\varphi$ together with $\varphi(0) = 0$ and $\varphi(1) = 1$: $a \le_L b \iff \varphi(a) \le \varphi(b)$, and $a = 1 \iff \varphi(a) = 1$.

(4) Suppose $u = \sup_L S$. Every $s \in S$ satisfies $s \le_L u$, so $\varphi(s) \le \varphi(u)$, giving $r := \sup_{[0,1]} \varphi(S) \le \varphi(u)$. Suppose for contradiction that $r < \varphi(u)$. Since $0 \le r < \varphi(u) \le 1$, density of $\mathbb{Q}$ in $\mathbb{R}$ gives a rational $t \in \mathbb{Q} \cap (r, \varphi(u))$. Set $w := \psi^{-1}(t) \in Q^*$. For every $s \in S$, $\varphi(s) \le r < t = \psi(w)$, so $s <_{Q^*} w$; yet $\psi(w) = t < \varphi(u)$, so $w <_{Q^*} u$.
- If $w \in L$, then $w$ is an upper bound of $S$ in $L$ with $w <_L u$, contradicting $u = \sup_L S$.
- If $w \in I_{(x,y)}$ for some jump $(x,y)$ of $L$, then $s <_{Q^*} w$ (with $s \in L$) implies $s \le_L x$ for every $s \in S$, so $x \in L$ is an upper bound of $S$ in $L$; meanwhile $w <_{Q^*} u$ (with $u \in L$) implies $y \le_L u$, so $x <_L y \le_L u$, again contradicting $u = \sup_L S$.
Hence $\sup_{[0,1]} \varphi(S) = \varphi(u)$. The proof for $\inf_L$ is completely dual (if $\varphi(v) < r' := \inf_{[0,1]} \varphi(S)$, pick $t \in \mathbb{Q} \cap (\varphi(v), r')$ and set $w = \psi^{-1}(t)$; if $w \in I_{(x,y)}$, then $y$ is a lower bound of $S$ in $L$ with $v \le_L x <_L y$, contradiction). $\square$

---

## 5. Proofs of Theorems 1 and 2

### Proof of Theorem 1 (1-Satisfiability)

We prove the cycle of implications:
$$\text{(i) }\Phi \text{ is 1-satisfiable in }\mathbf{G}_\infty^\triangle \implies \text{(ii) }\Psi_{\mathrm{sat}}(\Phi) \text{ is 1-satisfiable in }\mathbf{G}_\infty^\triangle \implies \text{(iii) }\mathrm{Sk}_{\mathrm{sat}}(\Phi) \text{ is }\mathrm{DTOE}\text{-satisfiable} \implies \text{(i)}.$$

**(i) $\Rightarrow$ (ii).** Let $\mathcal{I} = (D, v)$ be a $\mathbf{G}_\infty^\triangle$-interpretation with $\|\Phi\|_{\mathcal{I}} = 1$. Fix an arbitrary element $d_0 \in D$ (possible since $D \neq \emptyset$). Expand $\mathcal{I}$ to $\mathcal{I}^+ = (D, v^+)$ (keeping the same domain $D$ and interpretations of all original symbols) by setting, for every $B \in \mathrm{sub}(\Phi)$ and $\bar{d} \in D^{|\bar{y}_B|}$:
$$v^+(p_B)(\bar{d}) := \|B\|_{\mathcal{I}[\bar{d}/\bar{y}_B]} \in [0, 1].$$
For every non-vacuous $B = \exists x\, C$ and every $i \in \{0, \dots, k\}$, define $v^+(f_{B,i}) : D^{|\bar{y}_B|+|\bar{z}_i|} \to D$ as follows: given $(\bar{d}, \bar{e})$, if $v^+(e_i)(\bar{e}) < v^+(p_B)(\bar{d}) = \sup_{d \in D} v^+(p_C)(\bar{d}, d)$ (writing $(\bar{d}, d)$ for the assignment matching $\bar{y}_C[x \mapsto d]$), then $v^+(e_i)(\bar{e})$ is not an upper bound of $\{v^+(p_C)(\bar{d}, d) \mid d \in D\}$, so by definition of supremum there exists $d^* \in D$ with $v^+(e_i)(\bar{e}) < v^+(p_C)(\bar{d}, d^*)$; set $v^+(f_{B,i})(\bar{d}, \bar{e}) := d^*$ (and set it to $d_0$ when $v^+(p_B)(\bar{d}) \le v^+(e_i)(\bar{e})$). Dually, for every non-vacuous $B = \forall x\, C$ and $i \in \{0, \dots, k\}$, if $v^+(p_B)(\bar{d}) < v^+(e_i)(\bar{e})$, choose $d^* \in D$ with $v^+(p_C)(\bar{d}, d^*) < v^+(e_i)(\bar{e})$ and set $v^+(f_{B,i})(\bar{d}, \bar{e}) := d^*$ (else $d_0$). (This uses the Axiom of Choice for the Skolem functions.)

Then:
- The root clause $\{\top \le p_\Phi\}$ evaluates to $1$ because $v^+(p_\Phi) = \|\Phi\|_{\mathcal{I}} = 1$.
- Every propositional, constant, atomic, and vacuous-quantifier clause evaluates to $1$ by Lemma 1 (and $D \neq \emptyset$ for vacuous quantifiers).
- Every quantifier clause evaluates to $1$ by construction of $v^+(p_B)$ and $v^+(f_{B,i})$ (for $\exists$: $v^+(p_C)(\bar{d}, d) \le \sup_{d'} v^+(p_C)(\bar{d}, d') = v^+(p_B)(\bar{d})$, and either $v^+(p_B)(\bar{d}) \le v^+(e_i)(\bar{e})$ or $v^+(e_i)(\bar{e}) < v^+(p_C)(\bar{d}, v^+(f_{B,i})(\bar{d}, \bar{e}))$; dually for $\forall$).

Hence $\|\Psi_{\mathrm{sat}}(\Phi)\|_{\mathcal{I}^+} = 1$.

**(ii) $\Rightarrow$ (iii).** Suppose $\mathcal{I}^+ = (D, v^+)$ is a $\mathbf{G}_\infty^\triangle$-interpretation with $\|\Psi_{\mathrm{sat}}(\Phi)\|_{\mathcal{I}^+} = 1$. Since every $F_C$ takes values in $\{0, 1\}$, every clause $C \in \mathrm{Sk}_{\mathrm{sat}}(\Phi)$ holds under $\mathcal{I}^+$ for all tuples in $D$ with respect to the order $([0, 1], <, \le, 0, 1)$. Fix $d_0 \in D$ and pick any strict linear order $<_D$ on $D$. Define the single-sorted universe
$$U := \{0, 1\} \cup (0, 1) \cup \bigl(D \times (\mathbb{Q} \cap (0, 1))\bigr)$$
(taking the union disjoint between $[0, 1]$ and $D \times (\mathbb{Q} \cap (0, 1))$), ordered by placing $0$ least, then $D \times (\mathbb{Q} \cap (0, 1))$ ordered lexicographically by $(<_D, <)$, then $(0, 1)$ with the usual order, and $1$ greatest. Then $(U, <_U, \le_U, 0, 1)$ is a dense total order with endpoints $0 <_U 1$: for any $u <_U v$,
- $u = 0, v = (d, q) \implies (d, q/2)$;
- $u = 0, v \in (0, 1] \implies v/2$;
- $u = (d_1, q_1), v = (d_2, q_2) \implies (d_1, (q_1+q_2)/2)$ if $d_1 = d_2$, else $(d_1, (q_1+1)/2)$;
- $u = (d, q), v \in (0, 1] \implies (d, (q+1)/2)$;
- $u, v \in (0, 1] \implies (u+v)/2$.

Define the surjection $\pi : U \to D$ by $\pi(d, q) := d$ and $\pi(t) := d_0$ for $t \in [0, 1]$. Interpret every original and Skolem function/constant symbol $h$ (arity $r$) by $\hat{h}(u_1, \dots, u_r) := (v^+(h)(\pi(u_1), \dots, \pi(u_r)), \tfrac{1}{2}) \in U$, and every predicate symbol $p$ (original or Tseitin, arity $r$) by $\hat{p}(u_1, \dots, u_r) := v^+(p)(\pi(u_1), \dots, \pi(u_r)) \in [0, 1] \subseteq U$ (with $\hat{\bot} = 0$, $\hat{\top} = 1$). Notice that $\pi(\hat{h}(\bar{u})) = v^+(h)(\pi(\bar{u}))$ for every function/constant symbol $h$, so by structural induction on terms, $\hat{p}(t_1^{\mathcal{O}}(\bar{u}), \dots, t_m^{\mathcal{O}}(\bar{u})) = v^+(p)(t_1^{\mathcal{I}^+}(\pi(\bar{u})), \dots, t_m^{\mathcal{I}^+}(\pi(\bar{u})))$. Since the order $<_U$ restricts to the usual order $<$ on $[0, 1]$, every clause in $\mathrm{Sk}_{\mathrm{sat}}(\Phi)$ holds for all $\bar{u} \in U^{|\bar{u}_C|}$. Thus $\mathcal{O}$ is a $\mathrm{DTOE}$-model of $\mathrm{Sk}_{\mathrm{sat}}(\Phi)$ (and of $\mathrm{EE}_f \cup \mathrm{EP} \cup \mathrm{DO}$).

**(iii) $\Rightarrow$ (i).** Let $\mathcal{O} = (U, <, \le, 0, 1, \dots)$ be any $\mathrm{DTOE}$-model of $\mathrm{Sk}_{\mathrm{sat}}(\Phi)$. Because $\Phi$ is finite, the signature of $\mathrm{Sk}_{\mathrm{sat}}(\Phi)$ is finite (in particular countable). View $\mathcal{O}$ as a classical first-order structure in the language $\{<, \bot, \top\} \cup \{\text{original/Skolem functions}\} \cup \{p_B, q\}$. By the classical downward Löwenheim–Skolem theorem, $\mathcal{O}$ has a countable elementary substructure $\mathcal{M}' = (D', <', 0, 1, \{\hat{h}'\}, \{\hat{p}'\})$ (nonempty since $0, 1 \in D'$ and $0 <' 1$). Every universal sentence satisfied by $\mathcal{O}$ — in particular all clauses of $\mathrm{Sk}_{\mathrm{sat}}(\Phi)$, the total-order axioms, and the endpoint axioms $0 \le' u \le' 1$ — holds in $\mathcal{M}'$.

Define the subset of truth values
$$L := \{0, 1\} \cup \{\hat{p}'_E(\bar{d}) \mid E \in \mathrm{AQ}(\Phi),\ \bar{d} \in (D')^{|\bar{y}_E|}\} \subseteq D'.$$
Then $(L, <'|_L)$ is a countable linear order with minimum $0$ and maximum $1$ ($0 <' 1$). Apply Lemma 2 to $(L, <'|_L)$ to obtain the strictly increasing embedding $\varphi : L \hookrightarrow [0, 1]$ preserving $0, 1, \min, \max, \to, \triangle$, and all existing $\sup_L$ and $\inf_L$.

Define the $\mathbf{G}_\infty^\triangle$-interpretation $\mathcal{I}' = (D', v')$ in the original signature $\mathcal{L}$ by:
- $v'(g) := \hat{g}' : (D')^{\mathrm{ar}(g)} \to D'$ for every original function/constant symbol $g$;
- for every original predicate symbol $q$ and $\bar{d} \in (D')^{\mathrm{ar}(q)}$:
  $$v'(q)(\bar{d}) := \begin{cases} \varphi(\hat{q}'(\bar{d})) & \text{if } \hat{q}'(\bar{d}) \in L,\\ 0 & \text{otherwise.} \end{cases}$$

We prove by structural induction on $B \in \mathrm{sub}(\Phi)$ that for every tuple $\bar{d} \in (D')^{|\bar{y}_B|}$:
$$(a)\ \hat{p}'_B(\bar{d}) \in L \qquad\text{and}\qquad (b)\ \|B\|_{\mathcal{I}'[\bar{d}/\bar{y}_B]} = \varphi(\hat{p}'_B(\bar{d})).$$

- **$B = \bot$ / $B = \top$:** By Lemma 1, $\hat{p}'_B = 0 \in L$ (resp. $1 \in L$), and $\varphi(0) = 0 = \|\bot\|$ (resp. $\varphi(1) = 1 = \|\top\|$).
- **$B = q(t_1, \dots, t_m)$ (atomic):** Since $B \in \mathrm{AQ}(\Phi)$, $\hat{p}'_B(\bar{d}) \in L$. The clauses force $\hat{q}'(t_1^{\mathcal{M}'}(\bar{d}), \dots, t_m^{\mathcal{M}'}(\bar{d})) = \hat{p}'_B(\bar{d}) \in L$. Because $v'(g) = \hat{g}'$ for all original function symbols, $t_j^{\mathcal{I}'[\bar{d}/\bar{y}_B]} = t_j^{\mathcal{M}'}(\bar{d})$, so $\|B\|_{\mathcal{I}'[\bar{d}/\bar{y}_B]} = v'(q)(t_1^{\mathcal{M}'}(\bar{d}), \dots, t_m^{\mathcal{M}'}(\bar{d})) = \varphi(\hat{p}'_B(\bar{d}))$.
- **$B = C \land D, C \lor D, C \to D, \triangle C$:** By IH, the values of $\hat{p}'_C$ and $\hat{p}'_D$ (at the projections of $\bar{d}$ to $\bar{y}_C, \bar{y}_D$) lie in $L$ and map via $\varphi$ to the truth values of $C$ and $D$. By Lemma 1, $\hat{p}'_B(\bar{d})$ equals $\min_{<'}(a,b) \in \{a,b\} \subseteq L$, $\max_{<'}(a,b) \in \{a,b\} \subseteq L$, $a \to_{<'} b \in \{1, b\} \subseteq L$, or $\triangle_{<'} a \in \{0, 1\} \subseteq L$, respectively. By Lemma 2(3), $\varphi(\hat{p}'_B(\bar{d})) = \|B\|_{\mathcal{I}'[\bar{d}/\bar{y}_B]}$.
- **$B = \exists x\, C$:** Since $B \in \mathrm{AQ}(\Phi)$, $u := \hat{p}'_B(\bar{d}) \in L$.
  - If $x \notin \mathrm{FV}(C)$, the clauses force $u = \hat{p}'_C(\bar{d})$, so by IH and $D' \neq \emptyset$, $\|B\|_{\mathcal{I}'[\bar{d}/\bar{y}_B]} = \|C\|_{\mathcal{I}'[\bar{d}/\bar{y}_B]} = \varphi(\hat{p}'_C(\bar{d})) = \varphi(u)$.
  - If $x \in \mathrm{FV}(C)$, define $s_d := \hat{p}'_C(\bar{d}, d)$ for each $d \in D'$ (meaning $\hat{p}'_C$ applied to the tuple matching $\bar{y}_C[x \mapsto d]$), and let $S := \{s_d \mid d \in D'\}$. Since $D' \neq \emptyset$, $S$ is nonempty, and by IH $S \subseteq L$ with $\|C\|_{\mathcal{I}'[\bar{d}/\bar{y}_B, d/x]} = \varphi(s_d)$. The clause $\{p_C(\bar{y}_C) \le p_B(\bar{y}_B)\}$ implies $s_d \le' u$ for all $d \in D'$, so $u$ is an upper bound of $S$ in $L$. Now let $w \in L$ be any upper bound of $S$ in $L$, and suppose for contradiction that $w <' u$. Since $u \le' 1$, we have $w \neq 1$, so by definition of $L$ either $w = 0 = \hat{e}'_0$ (with $e_0 = \bot$) or $w = \hat{p}'_E(\bar{e}) = \hat{e}'_i(\bar{e})$ for some $E \in \mathrm{AQ}(\Phi)$ (corresponding to index $i \ge 1$) and some $\bar{e} \in (D')^{|\bar{z}_i|}$. Evaluating the clause $\{p_B(\bar{y}_B) \le e_i(\bar{z}_i),\ e_i(\bar{z}_i) < p_C(\bar{y}_C[x \mapsto f_{B,i}(\bar{y}_B, \bar{z}_i)])\}$ at $(\bar{d}, \bar{e})$ in $\mathcal{M}'$, the first disjunct $u \le' w$ is false, so putting $d^* := \hat{f}'_{B,i}(\bar{d}, \bar{e}) \in D'$ yields $w <' s_{d^*} \in S$, contradicting that $w$ is an upper bound of $S$. Hence $u = \sup_L S$. By Lemma 2(4),
    $$\|B\|_{\mathcal{I}'[\bar{d}/\bar{y}_B]} = \sup_{d \in D'} \|C\|_{\mathcal{I}'[\bar{d}/\bar{y}_B, d/x]} = \sup_{[0,1]} \varphi(S) = \varphi(u).$$
- **$B = \forall x\, C$:** Completely dual. Put $u := \hat{p}'_B(\bar{d}) \in L$. The vacuous case is identical. When $x \in \mathrm{FV}(C)$, let $S := \{s_d \mid d \in D'\} \subseteq L$. The clause $\{p_B(\bar{y}_B) \le p_C(\bar{y}_C)\}$ ensures $u \le' s_d$ for all $d \in D'$. If $w \in L$ is any lower bound of $S$ in $L$ and $u <' w$, then $w \neq 0$ (since $0 \le' u$), so $w = 1 = \hat{e}'_0$ (with $e_0 = \top$) or $w = \hat{p}'_E(\bar{e}) = \hat{e}'_i(\bar{e})$ for some $E \in \mathrm{AQ}(\Phi)$ and $\bar{e} \in (D')^{|\bar{z}_i|}$. Evaluating $\{e_i(\bar{z}_i) \le p_B(\bar{y}_B),\ p_C(\bar{y}_C[x \mapsto f_{B,i}(\bar{y}_B, \bar{z}_i)]) < e_i(\bar{z}_i)\}$ at $(\bar{d}, \bar{e})$ gives $s_{d^*} <' w$ for $d^* = \hat{f}'_{B,i}(\bar{d}, \bar{e}) \in D'$, contradiction. Thus $u = \inf_L S$, and Lemma 2(4) yields $\|B\|_{\mathcal{I}'[\bar{d}/\bar{y}_B]} = \inf_{[0,1]} \varphi(S) = \varphi(u)$.

Finally, applying (b) to $B = \Phi$ (where $\bar{y}_\Phi = \emptyset$) and using the root clause $\{\top \le p_\Phi\}$ (which gives $\hat{p}'_\Phi = 1$), we obtain $\|\Phi\|_{\mathcal{I}'} = \varphi(\hat{p}'_\Phi) = \varphi(1) = 1$. Thus $\Phi$ is 1-satisfiable in $\mathbf{G}_\infty^\triangle$. (Moreover, $D'$ is countable and all truth values of $\mathcal{I}'$ lie in $\mathbb{Q} \cap [0, 1]$.)

The equivalence with $\mathrm{MC}^*(\mathrm{Sk}_{\mathrm{sat}}(\Phi) \cup \mathrm{EE}_f \cup \mathrm{EP} \cup \mathrm{DO})$ containing no empty clause follows directly from Theorem `th:MC` of *LMCS* 2012. $\square$

### Proof of Theorem 2 (Validity)

Repeat the proof of Theorem 1 with the root clause $\{p_\Phi < \top\}$ in place of $\{\top \le p_\Phi\}$:
- **(i) $\Rightarrow$ (ii):** If $\|\Phi\|_{\mathcal{I}} < 1$, then $v^+(p_\Phi) = \|\Phi\|_{\mathcal{I}} < 1$, so $\{p_\Phi < \top\}$ evaluates to $1$, yielding $\Psi_{\mathrm{sat}}^-(\Phi)$ 1-satisfiable.
- **(ii) $\Rightarrow$ (iii):** Identical construction of $\mathcal{O}$ yields a $\mathrm{DTOE}$-model of $\mathrm{Sk}_{\mathrm{sat}}^-(\Phi)$.
- **(iii) $\Rightarrow$ (i):** Identical construction of $\mathcal{I}'$ yields $\hat{p}'_\Phi <' 1$, hence (by strict monotonicity of $\varphi$ and $\varphi(1) = 1$) $\|\Phi\|_{\mathcal{I}'} = \varphi(\hat{p}'_\Phi) < \varphi(1) = 1$.

Thus $\Phi$ is **not** valid in $\mathbf{G}_\infty^\triangle$ $\iff$ $\mathrm{Sk}_{\mathrm{sat}}^-(\Phi)$ is $\mathrm{DTOE}$-satisfiable $\iff$ $\Psi_{\mathrm{sat}}^-(\Phi)$ is 1-satisfiable in $\mathbf{G}_\infty^\triangle$. Finally, since every $F_{C_j}(\bar{u}_j)$ takes values only in $\{0, 1\}$, we have for any interpretation $\mathcal{J}$ (with nonempty domain $D$ and pairwise disjoint $\bar{u}_j$):
$$\|\mathrm{Sk}_{\mathrm{val}}(\Phi)\|_{\mathcal{J}} = 1 \iff \exists j \in \{1, \dots, M\}\,\exists \bar{d}_j \in D^{|\bar{u}_j|}:\ \|F_{C_j}(\bar{d}_j)\|_{\mathcal{J}} = 0 \iff \|\Psi_{\mathrm{sat}}^-(\Phi)\|_{\mathcal{J}} = 0 \iff \|\Psi_{\mathrm{sat}}^-(\Phi)\|_{\mathcal{J}} < 1.$$
Hence $\mathrm{Sk}_{\mathrm{val}}(\Phi)$ is valid in $\mathbf{G}_\infty^\triangle$ $\iff$ $\Psi_{\mathrm{sat}}^-(\Phi)$ is not 1-satisfiable in $\mathbf{G}_\infty^\triangle$ $\iff$ $\Phi$ is valid in $\mathbf{G}_\infty^\triangle$ $\iff$ $\mathrm{Sk}_{\mathrm{sat}}^-(\Phi)$ is $\mathrm{DTOE}$-unsatisfiable $\iff$ $\{\} \in \mathrm{MC}^*(\mathrm{Sk}_{\mathrm{sat}}^-(\Phi) \cup \mathrm{EE}_f \cup \mathrm{EP} \cup \mathrm{DO})$ (by Theorem `th:MC` of *LMCS* 2012). $\square$

---

## 6. Worked Examples (Chaining Resolution & Necessity of Global Context)

1. **Non-prenex $\mathbf{G}_\infty$-valid formula $C_2 := \forall x(B \to A(x)) \to (B \to \forall x A(x))$** (`scout-1`'s barrier formula in `notes/scout-1-attempt-2026-12-26.md`). Let $L = \forall x(B \to A(x))$ and $R_1 = \forall x A(x)$. In $\mathrm{Sk}_{\mathrm{sat}}^-(C_2)$:
   - Root + implication clauses force $p_{R_1} < p_B$ and $p_{R_1} < p_L$.
   - The $\mathrm{Sk}_{\mathrm{sat}}^-$ clause for $R_1$ paired with $e_i = p_B$ ($B$ is atomic, hence in $\mathrm{AQ}(C_2)$!) forces $A(f_{R_1, B}) < B$, so $p_{B \to A}(f_{R_1, B}) = A(f_{R_1, B}) < B$, hence $p_L \le A(f_{R_1, B}) < B$.
   - The clause for $R_1$ paired with $e_j = p_L$ ($L \in \mathrm{AQ}(C_2)$!) forces $A(f_{R_1, L}) < p_L < B$, so $p_{B \to A}(f_{R_1, L}) = A(f_{R_1, L}) < p_L$, contradicting $p_L \le p_{B \to A}(f_{R_1, L})$.
   `verify.py` (`CHECK_7_CHAINING_REFUTATIONS`) derives $\{\}$ mechanically via `chain_resolve` and `irreflexivity_resolve` directly from the clauses emitted by `sk_sat(C_2, "val")`. Removing $e_i = p_B$ from $\mathcal{E}_\forall$ leaves a satisfiable infinite countermodel on $D = \mathbb{N}$ with $B = \tfrac{1}{2}$, $A(n) = \tfrac{1}{2} + \tfrac{1}{n+4}$, $p_{R_1} = p_R = p_{C_2} = \tfrac{1}{4}$, $p_{B \to A}(n) = p_L = 1$ (`CHECK_10_NEGATIVE_ABLATIONS`).
2. **Non-prenex $\mathbf{G}_\infty^\triangle$-valid formula $\forall x \triangle A(x) \to \triangle \forall x A(x)$**, **$\mathbf{G}_\infty$-valid $\forall x (A(x) \lor B) \to (\forall x A(x) \lor B)$**, **$\mathbf{G}_\infty^\triangle$-valid $\exists x \forall y (\triangle p(y) \to p(x))$** (`BCF` Example 4.17, now without standard Skolemization!), and **1-unsatisfiable $\exists x (\triangle p(x) \land \neg\triangle p(x))$**: all mechanically refuted to $\{\}$ directly from `sk_sat` output in `CHECK_7_CHAINING_REFUTATIONS`.
3. **Classic non-prenex $\mathbf{G}_\infty$-invalid formula $F := \forall x \neg\neg A(x) \to \neg\neg \forall x A(x)$**, **$(\forall x A(x) \to B) \to \exists x(A(x) \to B)$**, and **1-satisfiable $\exists x p(x) \land \forall y \neg\triangle p(y)$**: exact symbolic $\mathbb{N}$-domain models of all emitted clauses in `CHECK_8_EXACT_INFINITE_MODELS`.

---

## 7. Verification Summary

Command:
```sh
.venv/bin/python -B -W error -u targets/baaz-lmcs2012-skolemization-full-ginfty/verify.py
```
Uses pure exact-integer arithmetic only (`import ast, sys`, zero floats, division, modulo, exponentiation, bitwise, or shift ops; AST self-audit enforced). Preserves all four checks from `scout-1` (`CHECK_1`–`CHECK_4`) and adds:
- `CHECK_5_TRANSLATOR_AND_SIZE`: full AST translator `sk_sat` + `sk_val`, α-conversion, clause length $\le 2$ (and $\le 3$), exact clause-count bound, and $\Sigma_1$ ($\forall$-free) structure of `sk_val`.
- `CHECK_6_FINITE_CHAIN_EQUIVALENCE`: exhaustive verification of both directions across 14 formulas (non-prenex, nested, shadowed variables, vacuous quantifiers, free vars inside quantifiers, function symbols, $\triangle$, no atoms) on finite chains $M \in \{1, 2, 3\}$ and domain sizes $|D| \in \{1, 2\}$ (plus gapped chain $\{0, 1, 2, 3, 4\}$ with atoms in $\{0, 2, 4\}$).
- `CHECK_7_CHAINING_REFUTATIONS`: mechanical `chain_resolve` / `irreflexivity_resolve` derivations of `{}` directly on clauses emitted by `sk_sat` for all five formulas in §6(1)–(2).
- `CHECK_8_EXACT_INFINITE_MODELS`: symbolic exact-order verification of all emitted clauses on $D = \mathbb{N}$ for all three formulas in §6(3).
- `CHECK_9_JUMP_FILLING_AND_CANTOR_PRESERVATION`: exact integer-pair rational verification (`p/q` via cross-multiplication, zero floats/division) of jump-filling density, endpoints, $\min/\max/\to/\triangle$, and $\sup/\inf$ preservation on two countable linear orders with jumps and non-attained limits.
- `CHECK_10_NEGATIVE_ABLATIONS`: concrete countermodels proving necessity of $e_0 = \bot$, $e_0 = \top$, global cross-subformula $e_i = p_B$ (for $C_2$), the $f_{B,i}$ clauses, and the upper/lower bound clause $p_C \le p_B$ / $p_B \le p_C$.
