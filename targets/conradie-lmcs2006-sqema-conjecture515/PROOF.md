# Constructive Proof of Conjecture 5.15 (Core Monadic $\mathbf{SQEMA}$)

- **Problem:** W. Conradie, V. Goranko, and D. Vakarelov, *Algorithmic correspondence and completeness in modal logic. I. The core algorithm SQEMA*, *Logical Methods in Computer Science* **2**(1:5), 2006, pp. 1–26 (`doi:10.2168/lmcs-2(1:5)2006`, `arXiv:cs/0602024v4`, `lmcs:2259`; `Submitted Sep. 28, 2005`, `Published Mar. 8, 2006` [metadata `2006-03-07`]; served VoR PDF `26` pp., `313,714` B, SHA-256 `37254a486b105de1a74f37e0e8f695ec5b91d3448da2f68b1b45e052d7c06b38`).
- **Conjecture 5.15 (p. 24, verbatim):**
  > All modal formulae on which **SQEMA** succeeds are locally equivalent to inductive formulae.
- **Answer:** **`TRUE`** — proved constructively below.

---

## Theorem and Proof Strategy

**Theorem 1 (Resolution of Conjecture 5.15).** *Let $\varphi \in \mathrm{ML}$ be any monadic modal formula on which the core algorithm $\mathbf{SQEMA}$ (Section 2, pp. 7–10) succeeds. Then there exists an explicitly constructible monadic inductive formula $\psi \in \mathrm{ML}$ (Definitions 5.5–5.9, pp. 21–22) that is locally frame equivalent to $\varphi$: for every Kripke frame $\mathfrak{F} = (W, R)$ and every world $w \in W$,*
$$(\mathfrak{F}, w) \models \varphi \;\Longleftrightarrow\; (\mathfrak{F}, w) \models \psi.$$

*(Remark: The proof holds identically even if Auxiliary Rules IV are extended with distributivity, idempotence, and modal distribution laws, and covers standalone formulae produced by Rules IV.5–IV.6.)*

**Architecture:** Instead of attempting to invert a successful $\mathbf{SQEMA}$ derivation into a $\mathrm{NegMIF}^*$-system (which is obstructed by Rule IV.2 cancellation and non-positive $\alpha$-formulae in Ackermann steps), we:
1. Reduce to a single disjunctive branch from Step 1 (Section 1).
2. Prove a **Proto-Safe / Proto-Quasi-Safe Invariant $(\mathcal{S}, \mathcal{Q})$** for the negated equations $\Psi(e) := \mathrm{NNF}(\neg e)$ alongside a **Tree-Main Partition** $E_t = E_t^{\mathrm{tree}} \sqcup E_t^{\mathrm{main}}$ maintained across every rule of $\mathbf{SQEMA}$ (Sections 2–3).
3. Eliminate pure safe expressions at Step 6 via an **Existential Spine-Unwinding Lemma** (Section 4).
4. Compile the resulting pure local frame condition directly into an explicit **monadic inductive formula** via a **Box-Formula Encoding and Bottom-Up Tree-Folding Compiler** (Section 5).

---

## 1. Reduction to a Single Disjunctive Branch

In Step 1 of $\mathbf{SQEMA}$ (pp. 7–8), $\neg\varphi$ is converted to negation normal form (NNF) and $\Diamond, \land$ are distributed over $\lor$ to obtain $\bigvee_{k=1}^m \alpha_k$, where each $\alpha_k \in \mathrm{ML}$ (no nominals or inverse modalities). Then $\mathbf{SQEMA}$ runs independently on each branch starting from $E_{k,0} = \{\mathbf{i} \to \alpha_k\}$, outputting a local first-order correspondent $\Phi_k(y_{\mathbf{i}})$ at Step 6, and returns $\bigwedge_{k=1}^m \Phi_k(y_{\mathbf{i}})$. By Theorem 4.15 (pp. 18–19), for every Kripke frame $\mathfrak{F} = (W, R)$ and world $w \in W$,
$$(\mathfrak{F}, w) \models \varphi \;\Longleftrightarrow\; \forall k \in \{1, \dots, m\},\; \mathfrak{F} \models \Phi_k(w).$$

Suppose that for each branch $k \in \{1, \dots, m\}$, we construct a monadic inductive formula $\psi^{(k)} \in \mathrm{ML}$ locally corresponding to $\Phi_k(y_{\mathbf{i}})$. Renaming propositional variables so that $\mathrm{PROP}(\psi^{(k)}) \cap \mathrm{PROP}(\psi^{(k')}) = \emptyset$ for $k \neq k'$, the conjunction
$$\psi \;:=\; \bigwedge_{k=1}^m \psi^{(k)}$$
is built from monadic inductive formulae by conjunction, hence is a monadic regular formula (Definition 5.7, p. 22). Since its box-formula subformulae are precisely those of the individual $\psi^{(k)}$ on pairwise disjoint variable sets, its dependency digraph (Definition 5.8, p. 22) is the disjoint union of the acyclic dependency digraphs of $\psi^{(1)}, \dots, \psi^{(m)}$, hence is acyclic. Thus $\psi$ is a monadic inductive formula (Definition 5.9, p. 22) locally frame equivalent to $\varphi$.

It therefore suffices to fix a single successful branch $E_0 = \{\mathbf{i} \to \alpha\}, E_1, \dots, E_r$ of $\mathbf{SQEMA}$ (with $\alpha \in \mathrm{ML}$) and construct a monadic inductive formula $\psi \in \mathrm{ML}$ whose local frame correspondent is $\Phi(y_{\mathbf{i}})$, the Step 6 output of $E_r$.

---

## 2. The Proto-Safe / Proto-Quasi-Safe Invariant $(\mathcal{S}, \mathcal{Q})$

Recall from Section 2.1 (p. 7) that $\mathbf{SQEMA}$ operates on systems of equations $\lambda \to \rho$ (together with standalone formulae produced by Auxiliary Rules IV.5 $\gamma \to \bot \Rightarrow \neg\gamma$ and IV.6 $\top \to \gamma \Rightarrow \gamma$), where every component formula lies in $\mathrm{ML}^+$. For any equation or standalone formula $e$, let $\Psi(e) := \mathrm{NNF}(\neg e)$ be the negation normal form of $\neg e$ obtained by driving negations inward to atomic propositions and nominals (using $\mathrm{NNF}(\neg(\lambda \to \rho)) = \mathrm{NNF}(\lambda) \land \mathrm{NNF}(\neg\rho)$, $\neg\Box\theta \equiv \Diamond\neg\theta$, $\neg\Diamond\theta \equiv \Box\neg\theta$, $\neg\Box^{-1}\theta \equiv \Diamond^{-1}\neg\theta$, $\neg\Diamond^{-1}\theta \equiv \Box^{-1}\neg\theta$, $\neg\top \equiv \bot$, and $\neg\bot \equiv \top$).

Define recursively two classes $\mathcal{S}$ (*proto-safe*) and $\mathcal{Q}$ (*proto-quasi-safe*) of $\mathrm{ML}^+$-formulae in NNF:
- **$\mathcal{S}$ (proto-safe):**
  1. Every nominal $j \in \mathcal{S}$, and $\bot \in \mathcal{S}$.
  2. If $\theta \in \mathcal{S}$, then $\Diamond^{-1}\theta \in \mathcal{S}$.
  3. If $\theta \in \mathcal{S}$ and $\eta \in \mathcal{Q}$, then $\theta \land \eta \in \mathcal{S}$ and $\eta \land \theta \in \mathcal{S}$.
  4. If $\theta_1, \theta_2 \in \mathcal{S}$, then $\theta_1 \lor \theta_2 \in \mathcal{S}$.
- **$\mathcal{Q}$ (proto-quasi-safe):**
  1. $\top, \bot \in \mathcal{Q}$, every propositional literal $p, \neg p \in \mathcal{Q}$, and $\mathcal{S} \subseteq \mathcal{Q}$.
  2. If $\eta_1, \eta_2 \in \mathcal{Q}$, then $\eta_1 \land \eta_2, \eta_1 \lor \eta_2, \Diamond\eta_1, \Box\eta_1 \in \mathcal{Q}$.

**Immediate syntactic facts:**
- Every formula in $\mathcal{Q}$ (hence in $\mathcal{S}$) is *syntactically closed* (Definition 4.8, p. 15): it contains no negated nominal $\neg j$ and no $\Box^{-1}$.
- Every subformula of a formula in $\mathcal{Q}$ (or $\mathcal{S}$) lies in $\mathcal{Q}$.
- None of $\top$, $p$, $\neg p$, $\Diamond\eta$, $\Box\eta$ lies in $\mathcal{S}$.
- If $\Diamond^{-1}\theta \in \mathcal{Q}$, then $\Diamond^{-1}\theta \in \mathcal{S}$ and hence $\theta \in \mathcal{S}$.
- Both $\mathcal{S}$ and $\mathcal{Q}$ are closed under commutativity and associativity of $\land$ and $\lor$: for example, $(A \land B) \land C \in \mathcal{S} \iff (A, B, C \in \mathcal{Q}$ and at least one of $A, B, C \in \mathcal{S}) \iff A \land (B \land C) \in \mathcal{S}$.

**Lemma 1 (Unsafe Replacement Lemma).**
1. *Let $\Phi \in \mathcal{S}$ (resp. $\Phi \in \mathcal{Q}$), let $\theta$ be a subformula occurrence in $\Phi$ with $\theta \notin \mathcal{S}$, and let $\eta \in \mathcal{Q}$. Then the formula $\Phi[\eta/\theta]$ obtained by replacing that occurrence of $\theta$ with $\eta$ belongs to $\mathcal{S}$ (resp. $\mathcal{Q}$).*
2. *Replacing any subformula occurrence in $\Phi \in \mathcal{S}$ (resp. $\Phi \in \mathcal{Q}$) by $\bot$ yields a formula in $\mathcal{S}$ (resp. $\mathcal{Q}$).*

*Proof.*
(1) Structural induction on $\Phi$. If $\theta$ is the whole formula $\Phi$, then $\theta \notin \mathcal{S}$ forces $\Phi \in \mathcal{Q}$, and $\eta \in \mathcal{Q}$. Suppose $\theta$ is a proper subformula of $\Phi$:
- $\Phi = \Diamond^{-1}\Phi_1 \in \mathcal{S}$: then $\Phi_1 \in \mathcal{S}$ contains $\theta$, so $\Phi_1[\eta/\theta] \in \mathcal{S}$ by IH, hence $\Diamond^{-1}\Phi_1[\eta/\theta] \in \mathcal{S}$.
- $\Phi = \Phi_1 \land \Phi_2 \in \mathcal{S}$: without loss of generality $\theta$ occurs in $\Phi_1$. Either $(\Phi_1 \in \mathcal{S}, \Phi_2 \in \mathcal{Q})$, giving $\Phi_1[\eta/\theta] \in \mathcal{S}$ by IH, or $(\Phi_1 \in \mathcal{Q}, \Phi_2 \in \mathcal{S})$, giving $\Phi_1[\eta/\theta] \in \mathcal{Q}$ by IH; in both cases $\Phi[\eta/\theta] \in \mathcal{S}$.
- $\Phi = \Phi_1 \lor \Phi_2 \in \mathcal{S}$: both $\Phi_1, \Phi_2 \in \mathcal{S}$, and IH preserves membership in $\mathcal{S}$ for the modified disjunct, so $\Phi[\eta/\theta] \in \mathcal{S}$.
- $\Phi \in \mathcal{Q} \setminus \mathcal{S}$: the main connective of $\Phi$ is $\land, \lor, \Diamond$, or $\Box$ with all immediate subformulae in $\mathcal{Q}$; IH preserves membership in $\mathcal{Q}$.

(2) Identical structural induction, using $\bot \in \mathcal{S} \subseteq \mathcal{Q}$. $\square$

**Lemma 2 (Nominal-Free Unsatisfiability and Rule IV.2 Safety).**
1. *Every nominal-free formula $\chi \in \mathcal{S}$ is unsatisfiable (semantically equivalent to $\bot$ on every Kripke model).*
2. *If $\gamma$ is any $\mathrm{ML}^+$-formula such that $\mathrm{NNF}(\gamma) \lor \mathrm{NNF}(\neg\gamma)$ occurs as a subformula of some $\Phi \in \mathcal{Q}$, then $\mathrm{NNF}(\gamma) \lor \mathrm{NNF}(\neg\gamma) \notin \mathcal{S}$.*

*Proof.*
(1) Structural induction on nominal-free $\chi \in \mathcal{S}$: $\bot$ is unsatisfiable, and $\Diamond^{-1}\chi_1$, $\chi_1 \land \eta$ ($\chi_1 \in \mathcal{S}$), and $\chi_1 \lor \chi_2$ ($\chi_1, \chi_2 \in \mathcal{S}$) preserve unsatisfiability.
(2) Because every subformula of $\Phi \in \mathcal{Q}$ lies in $\mathcal{Q}$, both $\mathrm{NNF}(\gamma)$ and $\mathrm{NNF}(\neg\gamma)$ are syntactically closed (no $\neg j$ and no $\Box^{-1}$). If $\gamma$ contained any nominal $j$, then $\neg j$ would occur in one of $\mathrm{NNF}(\gamma)$ or $\mathrm{NNF}(\neg\gamma)$, a contradiction; if $\gamma$ contained $\Diamond^{-1}$ or $\Box^{-1}$, then $\Box^{-1}$ would occur in one of them, a contradiction. Hence $\gamma$ is nominal-free. If $\mathrm{NNF}(\gamma) \lor \mathrm{NNF}(\neg\gamma) \in \mathcal{S}$, then Rule 4 of $\mathcal{S}$ gives both $\mathrm{NNF}(\gamma) \in \mathcal{S}$ and $\mathrm{NNF}(\neg\gamma) \in \mathcal{S}$, making both $\gamma$ and $\neg\gamma$ unsatisfiable by (1) — impossible on any non-empty Kripke model. $\square$

---

## 3. Tree-Main Partition and Invariance Along Any $\mathbf{SQEMA}$ Run

**Lemma 3 (Tree-Main Partition and Proto-Safe Invariant).** *Along any branch $E_0 = \{\mathbf{i} \to \alpha\}, E_1, \dots, E_r$ of $\mathbf{SQEMA}$ (with $\alpha \in \mathrm{ML}$), there exist for each $t \in \{0, \dots, r\}$ a finite directed tree $T_t = (V_t, F_t)$ rooted at $\mathbf{i}$ and a partition $E_t = E_t^{\mathrm{tree}} \sqcup E_t^{\mathrm{main}}$ such that:*
1. *Every equation (or standalone formula) in $E_t^{\mathrm{tree}}$ is pure (contains no propositional variables).*
2. *$\mathrm{NOM}(E_t^{\mathrm{main}}) \subseteq V_t$, while every alias nominal in $A_t := \mathrm{NOM}(E_t^{\mathrm{tree}}) \setminus V_t$ occurs exclusively in $E_t^{\mathrm{tree}}$.*
3. *For every Kripke frame $\mathfrak{F} = (W, R)$ and every assignment $g : V_t \to W$,*
   $$\exists g' : A_t \to W \text{ such that } (\mathfrak{F}, g \cup g') \models \bigwedge E_t^{\mathrm{tree}} \quad\Longleftrightarrow\quad \forall (j, k) \in F_t,\; g(j) R g(k).$$
4. *(**Invariant $\star\star$**) Every $e \in E_t^{\mathrm{main}}$ satisfies $\Psi(e) := \mathrm{NNF}(\neg e) \in \mathcal{S}$.*

*Proof.* By induction on $t = 0, \dots, r$.

- **Base case ($t = 0$):** Set $V_0 = \{\mathbf{i}\}$, $F_0 = \emptyset$, $E_0^{\mathrm{tree}} = \emptyset$, $E_0^{\mathrm{main}} = \{\mathbf{i} \to \alpha\}$. Properties (1)–(3) hold vacuously; since $\alpha \in \mathrm{ML}$, $\mathrm{NNF}(\neg\alpha) \in \mathrm{ML}_{\mathrm{NNF}} \subseteq \mathcal{Q}$, so $\Psi(\mathbf{i} \to \alpha) = \mathbf{i} \land \mathrm{NNF}(\neg\alpha) \in \mathcal{S}$.

- **Inductive step ($t \to t+1$):**
  - *Case A: Rule applied to an item $e \in E_t^{\mathrm{tree}}$.* Because $e$ is pure by (1), Step 3, Rule II (Ackermann), and Rule III (polarity switching) do not apply to $e$. Any rule of Groups I or IV replaces $e$ by one or two pure items placed in $E_{t+1}^{\mathrm{tree}}$ (keeping $E_{t+1}^{\mathrm{main}} = E_t^{\mathrm{main}}$ and $T_{t+1} = T_t$). If the $\Diamond$-rule is applied to $e$, its newly introduced nominal $k'$ is fresh and joins $A_{t+1} = A_t \cup \{k'\}$ (not occurring in $E_{t+1}^{\mathrm{main}}$), preserving (1)–(2); by the soundness of Group I and IV rules (Lemma 4.14, p. 18), existential global satisfiability over $A_{t+1}$ matches that over $A_t$, preserving (3); (4) is unchanged.
  - *Case B: $\Diamond$-rule applied to $e = (\mathbf{j} \to \Diamond\gamma) \in E_t^{\mathrm{main}}$, producing $\mathbf{j} \to \Diamond\mathbf{k}$ and $\mathbf{k} \to \gamma$ ($\mathbf{k}$ fresh).* By (2), $\mathbf{j} \in V_t$. Set $V_{t+1} := V_t \cup \{\mathbf{k}\}$, $F_{t+1} := F_t \cup \{(\mathbf{j}, \mathbf{k})\}$ (still a directed tree rooted at $\mathbf{i}$ since $\mathbf{j} \in V_t$ and $\mathbf{k} \notin V_t$). Place $\mathbf{j} \to \Diamond\mathbf{k}$ in $E_{t+1}^{\mathrm{tree}}$ and $\mathbf{k} \to \gamma$ in $E_{t+1}^{\mathrm{main}}$. Because $\mathbf{j} \to \Diamond\mathbf{k}$ is pure with frame semantics $g(\mathbf{j}) R g(\mathbf{k})$, (1)–(3) hold. For (4), $\Psi(\mathbf{j} \to \Diamond\gamma) = \mathbf{j} \land \Box\mathrm{NNF}(\neg\gamma) \in \mathcal{S}$ forces $\Box\mathrm{NNF}(\neg\gamma) \in \mathcal{Q}$, hence $\mathrm{NNF}(\neg\gamma) \in \mathcal{Q}$, so $\Psi(\mathbf{k} \to \gamma) = \mathbf{k} \land \mathrm{NNF}(\neg\gamma) \in \mathcal{S}$.
  - *Case C: Any other rule applied to $E_t^{\mathrm{main}}$.* Keeps $T_{t+1} = T_t$ and $E_{t+1}^{\mathrm{tree}} = E_t^{\mathrm{tree}}$, preserving (1)–(3). We check (4) for every rule from pp. 8–10 verbatim (noting that for any standalone formula $\delta$ produced by IV.5–IV.6, every rule acts inside $\Psi(\delta) = \mathrm{NNF}(\neg\delta)$ exactly as inside the right-hand side of $\top \to \delta$):
    - **$\land$-rule** ($\beta \to \gamma \land \delta \Downarrow \beta \to \gamma, \beta \to \delta$): Writing $\beta' = \mathrm{NNF}(\beta)$, $\gamma' = \mathrm{NNF}(\neg\gamma)$, $\delta' = \mathrm{NNF}(\neg\delta)$, we have $\beta' \land (\gamma' \lor \delta') \in \mathcal{S}$, so $\beta', \gamma', \delta' \in \mathcal{Q}$. By Rule 3 of $\mathcal{S}$, either $\beta' \in \mathcal{S}$ (giving $\beta' \land \gamma', \beta' \land \delta' \in \mathcal{S}$) or $\gamma' \lor \delta' \in \mathcal{S}$ (which by Rule 4 gives $\gamma', \delta' \in \mathcal{S}$, again yielding $\beta' \land \gamma', \beta' \land \delta' \in \mathcal{S}$).
    - **Left-shift $\lor$-rule & Right-shift $\lor$-rule** ($\beta \to \gamma \lor \delta \Leftrightarrow (\beta \land \neg\gamma) \to \delta$): $\Psi$ changes only by associativity of $\land$ between $\beta' \land (\gamma' \land \delta')$ and $(\beta' \land \gamma') \land \delta'$, preserving $\mathcal{S}$.
    - **Left-shift $\Box$-rule** ($\gamma \to \Box\delta \Downarrow \Diamond^{-1}\gamma \to \delta$): $\gamma' \land \Diamond\delta' \in \mathcal{S}$. Since $\Diamond\delta' \notin \mathcal{S}$, Rule 3 forces $\gamma' \in \mathcal{S}$ and $\Diamond\delta' \in \mathcal{Q}$ (hence $\delta' \in \mathcal{Q}$), giving $\Psi(\Diamond^{-1}\gamma \to \delta) = \Diamond^{-1}\gamma' \land \delta' \in \mathcal{S}$.
    - **Right-shift $\Box$-rule** ($\Diamond^{-1}\gamma \to \delta \Downarrow \gamma \to \Box\delta$): $\Diamond^{-1}\gamma' \land \delta' \in \mathcal{S}$. Since $\Diamond^{-1}\gamma' \in \mathcal{Q}$, we have $\Diamond^{-1}\gamma' \in \mathcal{S}$, hence $\gamma' \in \mathcal{S}$; since $\delta' \in \mathcal{Q}$, $\Diamond\delta' \in \mathcal{Q}$, giving $\Psi(\gamma \to \Box\delta) = \gamma' \land \Diamond\delta' \in \mathcal{S}$.
    - **Rule II (Ackermann-rule)** ($\alpha_1 \to p, \dots, \alpha_n \to p, \beta_1(p), \dots, \beta_m(p) \Rightarrow \beta_r[(\alpha_1 \lor \dots \lor \alpha_n)/p]$): By (1), all items mentioning $p$ lie in $E_t^{\mathrm{main}}$. (If $m = 0$, the $\alpha_s \to p$ are simply deleted, preserving (4).) For each $s \in \{1, \dots, n\}$, $\Psi(\alpha_s \to p) = \mathrm{NNF}(\alpha_s) \land \neg p \in \mathcal{S}$; since $\neg p \notin \mathcal{S}$, Rule 3 forces $\mathrm{NNF}(\alpha_s) \in \mathcal{S}$. Thus $\alpha' := \bigvee_{s=1}^n \mathrm{NNF}(\alpha_s) \in \mathcal{S} \subseteq \mathcal{Q}$ (empty disjunction $= \bot \in \mathcal{S}$). Because each $\beta_r(p)$ is negative in $p$, $p$ occurs only positively in $\Psi(\beta_r) \in \mathcal{S}$, so $\Psi(\beta_r[(\alpha_1 \lor \dots \lor \alpha_n)/p]) = \Psi(\beta_r)[\alpha'/p]$. Since $p \notin \mathcal{S}$ and $\alpha' \in \mathcal{Q}$, repeated application of Lemma 1(1) gives $\Psi(\beta_r[(\alpha_1 \lor \dots \lor \alpha_n)/p]) \in \mathcal{S}$.
    - **Step 3** (positive $p \mapsto \top$, negative $p \mapsto \bot$) **and Rule III** (polarity switch $p \leftrightarrow \neg p$): Both replace occurrences of literals $p, \neg p \notin \mathcal{S}$ inside $\Psi(e) \in \mathcal{S}$ by formulae in $\mathcal{Q}$ ($\top, \bot, \neg p, p$), preserving $\mathcal{S}$ by Lemma 1(1).
    - **Auxiliary Rules IV.1–IV.7:**
      - *IV.1* (commutativity/associativity of $\land, \lor$): $\mathcal{S}$ and $\mathcal{Q}$ are closed under both.
      - *IV.2* ($\gamma \lor \neg\gamma \Rightarrow \top$, $\gamma \land \neg\gamma \Rightarrow \bot$): In $\Psi(e) = \mathrm{NNF}(\neg e)$, any rewrite replacing a subformula with $\bot$ (namely $\gamma \lor \neg\gamma \Rightarrow \top$ under negative polarity, or $\gamma \land \neg\gamma \Rightarrow \bot$ under positive polarity) preserves $\mathcal{S}$ by Lemma 1(2). Any rewrite replacing a subformula with $\top$ replaces a subformula $\mathrm{NNF}(\gamma) \lor \mathrm{NNF}(\neg\gamma)$ or $\mathrm{NNF}(\neg\gamma) \lor \mathrm{NNF}(\gamma)$ of $\Psi(e)$, which is not in $\mathcal{S}$ by Lemma 2(2), so Lemma 1(1) preserves $\mathcal{S}$.
      - *IV.3 & IV.4* ($\top, \bot$ laws): Since $\gamma' \lor \top \notin \mathcal{S}$, replacing it with $\top \in \mathcal{Q}$ preserves $\mathcal{S}$ by Lemma 1(1); $\gamma' \land \bot \Rightarrow \bot$ preserves $\mathcal{S}$ by Lemma 1(2); $\gamma' \lor \bot \in \mathcal{S} \iff \gamma' \in \mathcal{S}$ and $\gamma' \land \top \in \mathcal{S} \iff \gamma' \in \mathcal{S}$ (using $\bot \in \mathcal{S} \subseteq \mathcal{Q}$ and $\top \notin \mathcal{S}$).
      - *IV.5 & IV.6* ($\gamma \to \bot \Rightarrow \neg\gamma$, $\gamma \to \top \Rightarrow \top$, $\bot \to \gamma \Rightarrow \top$, $\top \to \gamma \Rightarrow \gamma$): Tautologies $\top$ satisfy $\Psi(\top) = \bot \in \mathcal{S}$ (and may be dropped); $\Psi(\gamma \to \bot) = \mathrm{NNF}(\gamma) \land \top \in \mathcal{S} \iff \mathrm{NNF}(\gamma) = \Psi(\neg\gamma) \in \mathcal{S}$; $\Psi(\top \to \gamma) = \top \land \mathrm{NNF}(\neg\gamma) \in \mathcal{S} \iff \mathrm{NNF}(\neg\gamma) = \Psi(\gamma) \in \mathcal{S}$.
      - *IV.7* ($\neg\Diamond\neg \Leftrightarrow \Box$, $\neg\Box\neg \Leftrightarrow \Diamond$): Leaves $\Psi(e)$ unchanged. $\square$

---

## 4. Pure Safe Decomposition and the Existential Spine-Unwinding Lemma

At termination ($t = r$), all propositional variables have been eliminated, so every $e \in E_r^{\mathrm{main}}$ is **pure**, with nominals in $V_r$ and $\Psi(e) \in \mathcal{S}$. By Step 6 (pp. 8, 19) and Lemma 3(2)–(3), because alias nominals $A_r$ do not occur in $E_r^{\mathrm{main}}$, the local first-order correspondent $\Phi(y_{\mathbf{i}})$ returned by Step 6 satisfies, for every Kripke frame $\mathfrak{F} = (W, R)$ and world $w \in W$:
$$\mathfrak{F} \models \Phi(w) \;\Longleftrightarrow\; \forall g : V_r \to W \text{ with } g(\mathbf{i}) = w,\;\Bigg[\Big(\forall (j, k) \in F_r,\; g(j) R g(k)\Big) \longrightarrow \bigvee_{e \in E_r^{\mathrm{main}}} \exists x_0 \in W:\; (\mathfrak{F}, g), x_0 \models \Psi(e)\Bigg]. \tag{$\dagger$}$$

Let $\mathcal{K}$ and $\mathcal{Q}_{\mathrm{pure}}$ denote the pure (variable-free) fragments over nominals $V_r$:
- $\mathcal{K}$ (*pure safe expressions*): smallest class containing each $j \in V_r$, closed under $S \mapsto \Diamond^{-1} S$, and closed under $(S, Q) \mapsto S \land Q$ for $S \in \mathcal{K}$ and $Q \in \mathcal{Q}_{\mathrm{pure}}$.
- $\mathcal{Q}_{\mathrm{pure}}$ (*pure quasi-safe expressions*): smallest class containing $\top, \bot$, and $\mathcal{K}$, and closed under $\land, \lor, \Diamond, \Box$.

Write $\llbracket F \rrbracket^{\mathfrak{F}, g} := \{u \in W : (\mathfrak{F}, g), u \models F\}$; in particular $\llbracket j \rrbracket = \{g(j)\}$, $\llbracket \Diamond^{-1} S \rrbracket = R(\llbracket S \rrbracket) = \{v : \exists u \in \llbracket S \rrbracket,\, u R v\}$, $\llbracket \Diamond Q \rrbracket = R^{-1}(\llbracket Q \rrbracket)$, and $\llbracket \Box Q \rrbracket = \{u : \forall v\,(u R v \implies v \in \llbracket Q \rrbracket)\}$.

**Lemma 4 (Pure Safe Decomposition).**
1. *Every pure formula $\theta \in \mathcal{S}$ is semantically equivalent (over all $(\mathfrak{F}, g)$) to a finite disjunction $\bigvee_{s=1}^L S_s$ ($L \ge 0$, empty disjunction $= \bot$) with each $S_s \in \mathcal{K}$.*
2. *Every pure formula $\eta \in \mathcal{Q}$ is semantically equivalent to a formula in $\mathcal{Q}_{\mathrm{pure}}$.*

*Proof.* Simultaneous structural induction on pure $\theta \in \mathcal{S}$ and $\eta \in \mathcal{Q}$: $\bot$ is the empty disjunction ($L = 0$); $j \in \mathcal{K}$; $\Diamond^{-1}(\bigvee_{s=1}^L S_s) \equiv \bigvee_{s=1}^L \Diamond^{-1} S_s$ (with $\Diamond^{-1}\bot \equiv \bot$); $(\bigvee_{s=1}^L S_s) \land \eta \equiv \bigvee_{s=1}^L (S_s \land \eta')$ (with $\bot \land \eta' \equiv \bot$ and $\eta' \in \mathcal{Q}_{\mathrm{pure}}$ by IH); $\theta_1 \lor \theta_2$ concatenates the disjunctions; and in $\mathcal{Q}$, any $\theta \in \mathcal{S}$ is replaced by its equivalent finite disjunction of $\mathcal{K}$-expressions, which belongs to $\mathcal{Q}_{\mathrm{pure}}$. $\square$

**Lemma 5 (Existential Spine-Unwinding Lemma).** *For every $S \in \mathcal{K}$ and every $H \in \mathcal{Q}_{\mathrm{pure}}$, there exist a nominal $j \in V_r$ and a pure quasi-safe expression $Q \in \mathcal{Q}_{\mathrm{pure}}$ such that for every Kripke frame $\mathfrak{F} = (W, R)$ and every assignment $g : V_r \to W$,*
$$\exists x_0 \in W:\; x_0 \in \llbracket S \rrbracket^{\mathfrak{F}, g} \cap \llbracket H \rrbracket^{\mathfrak{F}, g} \;\Longleftrightarrow\; g(j) \in \llbracket Q \rrbracket^{\mathfrak{F}, g}.$$

*Proof.* Structural induction on $S \in \mathcal{K}$:
- **Base** $S = j$: $\exists x_0 \in \{g(j)\} \cap \llbracket H \rrbracket \iff g(j) \in \llbracket H \rrbracket$. Set $Q := H \in \mathcal{Q}_{\mathrm{pure}}$.
- **Step 1** $S = \Diamond^{-1} S_1$ ($S_1 \in \mathcal{K}$):
  $$\exists x_0 \in R(\llbracket S_1 \rrbracket) \cap \llbracket H \rrbracket \;\Longleftrightarrow\; \exists u \in \llbracket S_1 \rrbracket\,\exists x_0\,(u R x_0 \land x_0 \in \llbracket H \rrbracket) \;\Longleftrightarrow\; \exists u \in \llbracket S_1 \rrbracket \cap \llbracket \Diamond H \rrbracket.$$
  Since $\Diamond H \in \mathcal{Q}_{\mathrm{pure}}$, apply the induction hypothesis to $(S_1, \Diamond H)$.
- **Step 2** $S = S_1 \land H'$ ($S_1 \in \mathcal{K}$, $H' \in \mathcal{Q}_{\mathrm{pure}}$):
  $$\exists x_0 \in (\llbracket S_1 \rrbracket \cap \llbracket H' \rrbracket) \cap \llbracket H \rrbracket \;\Longleftrightarrow\; \exists x_0 \in \llbracket S_1 \rrbracket \cap \llbracket H' \land H \rrbracket.$$
  Since $H' \land H \in \mathcal{Q}_{\mathrm{pure}}$, apply the induction hypothesis to $(S_1, H' \land H)$. $\square$

Applying Lemma 4 to each $\Psi(e)$ ($e \in E_r^{\mathrm{main}}$) and Lemma 5 with $H = \top$ to each disjunct $S_s \in \mathcal{K}$ transforms ($\dagger$) into the exact equivalence:
$$\mathfrak{F} \models \Phi(w) \;\Longleftrightarrow\; \forall g : V_r \to W \text{ with } g(\mathbf{i}) = w,\;\Bigg[\Big(\forall (j, k) \in F_r,\; g(j) R g(k)\Big) \longrightarrow \bigvee_{j \in V_r} \big(g(j) \in \llbracket \widetilde{Q}_j \rrbracket^{\mathfrak{F}, g}\big)\Bigg], \tag{$\ddagger$}$$
where each $\widetilde{Q}_j \in \mathcal{Q}_{\mathrm{pure}}$ is the finite disjunction of all $Q \in \mathcal{Q}_{\mathrm{pure}}$ produced at node $j$ (empty disjunction $= \bot$).

---

## 5. Constructive Box-Formula Encoding and Tree-Folding MIF Compiler

Define the structural size $|F|$ of a pure expression by $|\top| = |\bot| = |j| = 1$, $|\Diamond^{-1} S| = |\Diamond Q| = |\Box Q| = |S| + 1$, and $|A \land B| = |A \lor B| = |A| + |B| + 1$.

**Lemma 6 (Spine Decomposition of $\mathcal{K}$).** *Every $S \in \mathcal{K}$ can be written as a spine*
$$S \;=\; Q_d \land \Diamond^{-1}\Big(Q_{d-1} \land \Diamond^{-1}\Big(\cdots \Diamond^{-1}\big(Q_0 \land j\big)\cdots\Big)\Big) \qquad (d \ge 0,\; j \in V_r),$$
*where each $Q_0, \dots, Q_d \in \mathcal{Q}_{\mathrm{pure}}$ is built using $\top, \bot, \land, \lor, \Diamond, \Box$ from safe expressions $E' \in \mathcal{K}$ of strictly smaller structural size $|E'| < |S|$.*

*Proof.* Structural induction on $S \in \mathcal{K}$: $j$ has spine $(j; \top)$ ($d = 0$); $\Diamond^{-1} S_1$ appends $Q_d = \top$; $S_1 \land Q$ replaces the outermost $Q_d$ by $Q_d \land Q$, and every safe expression $E'$ occurring in $Q$ satisfies $|E'| \le |Q| < |S_1| + |Q| + 1 = |S|$. (Note that the base formula $j$ has no safe subexpressions in $Q_0 = \top$.) $\square$

Let $\mathcal{E}_{\mathrm{safe}} \subset \mathcal{K}$ be the finite set of all safe subexpressions occurring anywhere inside $\{\widetilde{Q}_j : j \in V_r\}$, closed under taking maximal safe subexpressions inside the spine components $Q_0, \dots, Q_d$ of each element. Assign to each $E \in \mathcal{E}_{\mathrm{safe}}$ a distinct fresh propositional variable $p_E$. For any $Q \in \mathcal{Q}_{\mathrm{pure}}$ whose maximal safe subexpressions lie in $\mathcal{E}_{\mathrm{safe}}$, let $Q^T \in \mathrm{ML}$ be the **positive** modal formula (built from $\top, \bot, \{p_E\}$ using $\land, \lor, \Diamond, \Box$) obtained by replacing every maximal safe subexpression $E \in \mathcal{E}_{\mathrm{safe}}$ with $p_E$.

For each $E \in \mathcal{E}_{\mathrm{safe}}$ with spine $(j_E; Q_0, \dots, Q_d)$ from Lemma 6, define its **box-formula** (Definitions 5.5–5.6, p. 21):
$$B_E \;:=\; Q_0^T \to \Box\Big(Q_1^T \to \Box\Big(\cdots \Box\big(Q_d^T \to p_E\big)\cdots\Big)\Big).$$
*(When $d = 0$, $B_E := Q_0^T \to p_E$, which is a box-formula of $p_E$ by Definition 5.5 clauses (1) and (3); every $Q_r^T$ is positive, possibly $\top$ or $\bot$.)*

Assign to each tree node $j \in V_r$:
$$f(j) \;:=\; \{B_E : E \in \mathcal{E}_{\mathrm{safe}},\; j_E = j\}, \qquad P(j) \;:=\; \widetilde{Q}_j^T.$$

**Lemma 7 (Exact Minimal Valuation of $\{f(j)\}_{j \in V_r}$).** *Fix any Kripke frame $\mathfrak{F} = (W, R)$ and assignment $g : V_r \to W$. Define the valuation $\theta_{\min}(p_E) := \llbracket E \rrbracket^{\mathfrak{F}, g}$ for every $E \in \mathcal{E}_{\mathrm{safe}}$. Then:*
1. *For every $j \in V_r$ and every $\beta \in f(j)$, $(\mathfrak{F}, \theta_{\min}), g(j) \models \beta$.*
2. *For every valuation $\theta$ on $\{p_E : E \in \mathcal{E}_{\mathrm{safe}}\}$ such that $(\mathfrak{F}, \theta), g(j) \models \beta$ for all $j \in V_r$ and $\beta \in f(j)$, we have $\theta_{\min}(p_E) \subseteq \theta(p_E)$ for all $E \in \mathcal{E}_{\mathrm{safe}}$.*
3. *For every $j \in V_r$, $(\mathfrak{F}, \theta_{\min}), g(j) \models P(j) \iff g(j) \in \llbracket \widetilde{Q}_j \rrbracket^{\mathfrak{F}, g}$.*

*Proof.* For any $E \in \mathcal{E}_{\mathrm{safe}}$ with spine $(j_E; Q_0, \dots, Q_d)$ and any valuation $\theta$, define $U_0(\theta) := \{g(j_E)\} \cap \llbracket Q_0^T \rrbracket^{\theta}$ and $U_s(\theta) := R(U_{s-1}(\theta)) \cap \llbracket Q_s^T \rrbracket^{\theta}$ for $1 \le s \le d$. By downward induction on $s = d, d-1, \dots, 0$ (using that $R(\cdot)$ and $(\cdot) \cap \llbracket Q_s^T \rrbracket^{\theta}$ distribute over unions), writing $B_{E, s} := Q_s^T \to \Box(\cdots \Box(Q_d^T \to p_E)\cdots)$ ($B_{E, d} := Q_d^T \to p_E$), every subset $U \subseteq W$ satisfies
$$\big(\forall u \in U,\; (\mathfrak{F}, \theta), u \models B_{E, s}\big) \;\Longleftrightarrow\; R^{d-s}\text{-image}(U) \subseteq \theta(p_E),$$
where specifically at $s = 0$ and $U = \{g(j_E)\}$ this reads
$$(\mathfrak{F}, \theta), g(j_E) \models B_E \;\Longleftrightarrow\; U_d(\theta) \subseteq \theta(p_E).$$
*(Explicit check of the downward step: for $s = d$, $\forall u \in U,\, (u \in \llbracket Q_d^T \rrbracket^\theta \implies u \in \theta(p_E)) \iff U \cap \llbracket Q_d^T \rrbracket^\theta \subseteq \theta(p_E)$. For $s < d$, $\forall u \in U,\, (u \in \llbracket Q_s^T \rrbracket^\theta \implies \forall v \in R(u),\, v \models B_{E, s+1}) \iff \forall v \in R(U \cap \llbracket Q_s^T \rrbracket^\theta),\, v \models B_{E, s+1}$; iterating from $U = \{g(j_E)\}$ yields $U_d(\theta) \subseteq \theta(p_E)$ verbatim.)*

We now prove (1) and (2) by strong induction on $|E|$:
- Every variable $p_{E'}$ appearing in $Q_0^T, \dots, Q_d^T$ satisfies $|E'| < |E|$ (Lemma 6).
- For (1), structural induction on each $Q_s$ using $\theta_{\min}(p_{E'}) = \llbracket E' \rrbracket^{\mathfrak{F}, g}$ gives $\llbracket Q_s^T \rrbracket^{\theta_{\min}} = \llbracket Q_s \rrbracket^{\mathfrak{F}, g}$, whence $U_d(\theta_{\min}) = \llbracket E \rrbracket^{\mathfrak{F}, g} = \theta_{\min}(p_E)$, so $(\mathfrak{F}, \theta_{\min}), g(j_E) \models B_E$.
- For (2), let $\theta$ satisfy all $f(j)$ at $g(j)$. By IH, $\theta_{\min}(p_{E'}) \subseteq \theta(p_{E'})$ for all $p_{E'}$ occurring in $Q_0^T, \dots, Q_d^T$. Since each $Q_s^T$ is positive (upward monotone), $\llbracket Q_s \rrbracket^{\mathfrak{F}, g} = \llbracket Q_s^T \rrbracket^{\theta_{\min}} \subseteq \llbracket Q_s^T \rrbracket^{\theta}$ for every $s$, whence $\theta_{\min}(p_E) = U_d(\theta_{\min}) \subseteq U_d(\theta) \subseteq \theta(p_E)$.
- Claim (3) follows immediately by structural induction on $\widetilde{Q}_j \in \mathcal{Q}_{\mathrm{pure}}$ since $\theta_{\min}(p_E) = \llbracket E \rrbracket^{\mathfrak{F}, g}$. $\square$

Finally, fold the finite rooted tree $T_r = (V_r, F_r)$ bottom-up from the leaves to the root $\mathbf{i}$:
$$\psi_j \;:=\; \Big(\bigvee_{\beta \in f(j)} \neg\beta\Big) \;\lor\; P(j) \;\lor\; \bigvee_{(j, k) \in F_r} \Box\psi_k \qquad (j \in V_r),$$
and define $\psi := \psi_{\mathbf{i}} \in \mathrm{ML}$ (with empty disjunction $= \bot$).

**Verification of Definitions 5.5–5.9 (pp. 21–22):**
1. *Monadic regularity (Definition 5.7):* $\psi$ is built from $\bot$, positive formulae $P(j)$, and negated box-formulae $\neg B_E$ using only $\lor$ and $\Box$.
2. *Acyclicity of the dependency digraph (Definitions 5.8–5.9):* Consider *every* subformula of $\psi$ that is a box-formula (Definition 5.6):
   - Each $B_E \in f(j)$ (and any box-formula suffix of $B_E$) has head $p_E$ (note $p_E$ occurs strictly once in $B_E$, as its head, since every variable $p_{E'}$ in $Q_0^T, \dots, Q_d^T$ satisfies $|E'| < |E|$), and every inessential variable $p_{E'}$ in it satisfies $|E'| < |E|$.
   - Inside any positive formula $P(j)$ or $Q_s^T$ (which contains no $\to$ or $\neg$), the only box-formula subformulae are boxed atoms $\Box^m p_{E'}$ ($m \ge 0$), which contain zero inessential variables and add zero edges.
   - No formula whose main connective is $\lor$ or $\neg$ is a box-formula, so $\Box\psi_k$ is not a box-formula unless $\psi_k$ is itself a boxed atom (again contributing zero edges).
   Hence every directed edge $(p_{E'}, p_E)$ in the dependency digraph of $\psi$ satisfies $|E'| < |E|$, so the dependency digraph is strictly acyclic. Therefore $\psi$ is a **monadic inductive formula** (Definition 5.9).

**Verification of Exact Local Frame Equivalence:**
Because $\neg\psi_j \equiv \big(\bigwedge_{\beta \in f(j)} \beta\big) \land \neg P(j) \land \bigwedge_{(j, k) \in F_r} \Diamond(\neg\psi_k)$ and distinct children $k$ of $j$ in the tree $T_r = (V_r, F_r)$ root pairwise disjoint subtrees, a bottom-up induction on $T_r$ yields for every valuation $\theta$ and world $w \in W$:
$$(\mathfrak{F}, \theta), w \models \neg\psi_{\mathbf{i}} \;\Longleftrightarrow\; \exists g : V_r \to W \text{ with } g(\mathbf{i}) = w,\; \forall (u, v) \in F_r\,(g(u) R g(v)),\; \text{and } \forall u \in V_r,\; (\mathfrak{F}, \theta), g(u) \models \Big(\bigwedge f(u)\Big) \land \neg P(u).$$
Quantifying $\exists \theta$ on the left and commuting $\exists \theta\,\exists g \iff \exists g\,\exists \theta$ on the right gives:
$$(\mathfrak{F}, w) \not\models \psi_{\mathbf{i}} \;\Longleftrightarrow\; \exists g : V_r \to W \text{ with } g(\mathbf{i}) = w,\; \forall (u, v) \in F_r\,(g(u) R g(v)),\; \text{and } \exists \theta\,\Big[\forall u \in V_r,\, g(u) \models \bigwedge f(u) \;\land\; \forall u \in V_r,\, g(u) \not\models P(u)\Big].$$
Because every $P(u)$ is positive (upward monotone in $\theta$) and $\theta_{\min}$ is the pointwise minimum valuation satisfying $\forall u \in V_r,\, g(u) \models \bigwedge f(u)$ (Lemma 7(1)–(2)), such a valuation $\theta$ exists iff $\theta_{\min}$ satisfies $\forall u \in V_r,\, (\mathfrak{F}, \theta_{\min}), g(u) \not\models P(u)$, which by Lemma 7(3) holds iff $\forall u \in V_r,\, g(u) \notin \llbracket \widetilde{Q}_u \rrbracket^{\mathfrak{F}, g}$. Negating both sides recovers ($\ddagger$) verbatim:
$$(\mathfrak{F}, w) \models \psi_{\mathbf{i}} \;\Longleftrightarrow\; \mathfrak{F} \models \Phi(w). \qquad \square$$

---

## 6. Relation to Prior Work and Verification

- **Prior work:** Stanislav Kikot (*An extension of Kracht's theorem to generalized Sahlqvist formulas*, *JANCL* **19**(2):227–251, 2009; `arXiv:1003.2603v1`) characterizes the first-order frame correspondents of generalized Sahlqvist (= monadic inductive) formulae via safe and quasi-safe set expressions, without connecting them to $\mathbf{SQEMA}$'s pure outputs or Conjecture 5.15. Inverse-correspondence results for ALBA (`arXiv:2405.01262`, Prop. 5.15 / Thm. 5.22; *APAL* 2025) reverse `Flat(ALBA(inductive))` for already-inductive inputs rather than arbitrary $\mathbf{SQEMA}$-succeeding runs (with polarity switching, Rule IV.2 cancellation, or non-positive $\alpha$-substitutions). Here both the Proto-Safe Invariant and the Box-Formula/Tree-Folding MIF Compiler are proved completely from scratch.
- **Computational verification ([verify.py](verify.py)):** Pure exact-integer Python (`ast`, `sys` only; zero floats, division, modulo, exponentiation, bitwise, or shift operations; `open_calls == 1`) implementing the $(\mathcal{S}, \mathcal{Q})$ invariant checker, the verbatim Definitions 5.5–5.9 MIF checker, and the complete pure-$\mathbf{SQEMA}$-to-MIF constructive compiler, verifying 10 benchmark traces (including Examples 3.1–3.3, polarity switching, cyclic Rule IV.2 cancellation, non-regular mixed-polarity $\alpha_p(q, r)$ + `Right-shift ∨` + Rule IV.2 + $\Box\bot$, nested $\Diamond^{-1}$, multi-branch conjunction, `Right-shift □` round-trip, and pure tree-edge aliasing) across all `530` Kripke frames of size $\le 3$ (`1,570` pointed frames) with `0` mismatches.
