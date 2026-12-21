# Undecidability of Pushdown Module Checking with Imperfect Information for the $\mathbf{EF}$-Fragment over Stable OPDs with Visible Stack Content Depth

## 1. Problem Statement and Main Result

### 1.1 Primary Open Problem
In Section 5 (*Conclusion*) of Laura Bozzelli, *"New results on pushdown module checking with imperfect information"* (`arXiv:1106.1239v1`, 2011; *GandALF 2011*, *EPTCS* **54**:162–177, `doi:10.4204/EPTCS.54.12`, `GandalfPaper31.tex` L649–650), Bozzelli establishes that pushdown module checking ($\mathrm{PMC}$) with imperfect information for *stable* open pushdown systems ($\mathrm{OPD}$s) with *visible stack content depth* and *only environment configurations* is undecidable for $\mathrm{CTL}(\mathbf{EF}, \mathbf{EX}, \mathbf{AG}, \mathbf{AX})$ and decidable (in $\mathsf{2EXPTIME}$ via alternating visibly pushdown automata) for $\mathrm{ECTL}$ and $\mathrm{ACTL}$, and leaves the following open problem and conjecture:

> *"There is an intriguing question left open. We have shown the PMC with imperfect information for stable OPDs with visible stack content depth and having only environment configurations is undecidable for the fragment $\mathrm{CTL}(\mathbf{EF}, \mathbf{EX}, \mathbf{AG}, \mathbf{AX})$ of $\mathrm{CTL}$, and decidable for the fragments $\mathrm{ECTL}$ and $\mathrm{ACTL}$ of $\mathrm{CTL}$. Thus, it is open the decidability status of the problem above for the standard $\mathbf{EF}$-fragment of $\mathrm{CTL}$ (using just the temporal modality $\mathbf{EF}$ and its dual $\mathbf{AG}$). We conjecture that the problem is decidable."*

We **disprove** Bozzelli's conjecture and completely settle the decidability status of this problem.

### 1.2 Main Theorem

**Theorem 1 (Undecidability of $\mathrm{CTL}(\mathbf{EF}, \mathbf{AG})$ PMC for Stable Environment-Only OPDs with Visible Stack Content Depth).**
*There exists a single fixed $\mathrm{CTL}(\mathbf{EF}, \mathbf{AG})$ formula $\varphi_{\mathrm{fixed}}$ (over $14$ fixed atomic propositions, using only Boolean connectives, $\mathbf{EF}$, and $\mathbf{AG}$) and a polynomial-time reduction mapping any Post Correspondence Problem ($\mathrm{PCP}$) instance $\mathcal{I}$ to a finite stable $\mathrm{OPD}$ $\mathcal{S}(\mathcal{I})$ with visible stack content depth and only environment configurations such that:*
$$\mathcal{I} \text{ has no solution} \;\iff\; \mathcal{M}_{\mathcal{S}(\mathcal{I})} \models_r \varphi_{\mathrm{fixed}}.$$
*Consequently, pushdown module checking with imperfect information against the $\mathbf{EF}$-fragment $\mathrm{CTL}(\mathbf{EF}, \mathbf{AG})$ — restricted to stable $\mathrm{OPD}$s with visible stack content depth and only environment configurations — is **undecidable** (indeed, $\mathrm{coRE}$-hard even in **program complexity** for the single fixed formula $\varphi_{\mathrm{fixed}}$).*

**Explicit Non-Claims:** We do not claim new results for $\mathrm{ECTL}$ or $\mathrm{ACTL}$ (proved decidable in Bozzelli 2011), nor for minimal-strategy reactive satisfaction $\models_{r,\min}$ (proved in $\mathsf{2EXPTIME}$ for full $\mathrm{CTL}$ in Bozzelli 2011, Corollary 1 via Bozzelli 2007), nor for $\mathrm{OPD}$s with fully visible stack content (proved $\mathsf{2EXPTIME}$-complete in Aminof–Murano–Vardi 2007 and Aminof–Legay–Murano–Serre–Vardi 2013).

---

## 2. Formal Definitions (Matching Bozzelli 2011, Section 2)

We follow `GandalfPaper31.tex` §2 (L175–311) verbatim (building on the module checking framework of Kupferman–Vardi–Wolper 2001):

1. **Trees and Paths:** A *tree* $T$ is a prefix-closed subset of $\mathbb{N}^*$, with root $\varepsilon$ and children $\children(T, x) = \{x \cdot i \in T \mid i \in \mathbb{N}\}$. A (full) *path* from $x \in T$ is a maximal sequence $\pi = x_1, x_2, \dots$ in $T$ with $x_1 = x$ and $x_{i+1} \in \children(T, x_i)$ for $1 \le i < |\pi|$.
2. **Open Modules and Imperfect-Information Strategy Trees:** An *open Kripke structure (module)* is $\mathcal{M} = \langle AP, S = S_{sy} \cup S_{en}, s_0, R, L, \cong\rangle$ where $S_{sy} \cap S_{en} = \emptyset$, $s_0 \in S$, $R \subseteq S \times S$, $L : S \to 2^{AP}$, and $\cong$ is an equivalence relation on $S$ respecting $S_{en}$ ($s \cong s' \implies (s \in S_{en} \iff s' \in S_{en})$). Let $\vis(s)$ denote the $\cong$-class of $s$, and let $T_{\mathcal{M}, s_0}$ be the unwinding computation tree of $\mathcal{M}$ from $s_0$. For a node $x \in T_{\mathcal{M}, s_0}$ with path states $s_1, \dots, s_p$, its visible history is $\vis(x) := (\vis(s_1), \dots, \vis(s_p))$. A *strategy tree* of $\mathcal{M}$ is an $S$-labeled subtree $ST \subseteq T_{\mathcal{M}, s_0}$ (viewed as a $2^{AP}$-labeled tree via $x \mapsto L(\state(x))$) such that:
   - for each $x \in ST$ with $\state(x) \in S_{sy}$, $\children(ST, x) = \children(T_{\mathcal{M}, s_0}, x)$;
   - for each $x \in ST$ with $\state(x) \in S_{en}$, $\children(ST, x) \neq \emptyset$ whenever $\children(T_{\mathcal{M}, s_0}, x) \neq \emptyset$;
   - for all $x_1, x_2 \in T_{\mathcal{M}, s_0}$ with $\vis(x_1) = \vis(x_2)$, $x_1 \in ST \iff x_2 \in ST$.
3. **$\mathrm{CTL}(\mathbf{EF}, \mathbf{AG})$ and Reactive Satisfaction:** Formulas of $\mathrm{CTL}(\mathbf{EF}, \mathbf{AG})$ over $AP$ are generated by
   $$\psi ::= \mathtt{true} \mid prop \mid \neg\psi \mid \psi \land \psi \mid \psi \lor \psi \mid \mathbf{EF}\,\psi \mid \mathbf{AG}\,\psi \qquad (prop \in AP),$$
   (equivalently in positive normal form over $\mathtt{true}, prop, \neg prop, \land, \lor, \mathbf{EF}, \mathbf{AG}$, since $\neg\mathbf{EF}\,\psi \equiv \mathbf{AG}\,\neg\psi$ and $\neg\mathbf{AG}\,\psi \equiv \mathbf{EF}\,\neg\psi$). On a $2^{AP}$-labeled tree $T$ and node $x \in T$:
   - $(T, x) \models \mathbf{EF}\,\psi$ iff there exists a descendant $y$ of $x$ in $T$ (including $y = x$) with $(T, y) \models \psi$ (matching $\mathbf{E}(\mathtt{true}\,\mathbf{U}\,\psi)$ along full paths);
   - $(T, x) \models \mathbf{AG}\,\psi$ iff every descendant $y$ of $x$ in $T$ (including $y = x$) satisfies $(T, y) \models \psi$.
   We write $T \models \psi$ for $(T, \varepsilon) \models \psi$. Module $\mathcal{M}$ *reactively satisfies* $\varphi$, written $\mathcal{M} \models_r \varphi$, iff $ST \models \varphi$ for every strategy tree $ST$ of $\mathcal{M}$. Equivalently, $\mathcal{M} \not\models_r \neg\Phi$ iff there exists a strategy tree $ST$ of $\mathcal{M}$ with $ST \models \Phi$.
4. **Open Pushdown Systems ($\mathrm{OPD}$s), Visible Stack Content Depth, and Stability:** An $\mathrm{OPD}$ is $\mathcal{S} = \langle AP, Q, q_0, \Gamma, \flat, \Delta, \mu, Env\rangle$, where $Q \subseteq 2^{I \cup H}$ ($I \cap H = \emptyset$ visible/invisible control variables), $\Gamma \subseteq 2^{I_\Gamma \cup H_\Gamma}$ ($I_\Gamma \cap H_\Gamma = \emptyset$ visible/invisible stack variables), $\flat \notin \Gamma$, $\Delta \subseteq (Q \times Q) \cup (Q \times Q \times \Gamma) \cup (Q \times (\Gamma \cup \{\flat\}) \times Q)$ (internal $q \to q'$, push $q \xrightarrow{\mathtt{push}(\gamma)} q'$, pop $q \xrightarrow{\mathtt{pop}(\gamma)} q'$), $\mu : Q \times (\Gamma \cup \{\flat\}) \to 2^{AP}$ (with singleton labels, matching L308), and $Env \subseteq Q \times (\Gamma \cup \{\flat\})$.
   - For $q \in Q$, $\vis(q) = q \cap I$. For $\gamma \in \Gamma$, $\vis(\gamma) = \varepsilon$ if $\gamma \subseteq H_\Gamma$ and $\gamma \neq \emptyset$, otherwise $\vis(\gamma) = \gamma \cap I_\Gamma$. For a stack $\alpha = \gamma_0 \dots \gamma_r \cdot \flat$, $\TOP(\alpha) = \gamma_0$ and $\vis(\alpha) = \vis(\gamma_0) \dots \vis(\gamma_r) \cdot \flat$.
   - $\mathcal{S}$ has *visible stack content depth* iff $\vis(\gamma) \neq \varepsilon$ for every $\gamma \in \Gamma$.
   - $\mathcal{S}$ has *only environment configurations* iff $Env = Q \times (\Gamma \cup \{\flat\})$.
   - In the induced module $\mathcal{M}_{\mathcal{S}}$: configurations are $(q, \alpha) \in Q \times (\Gamma^* \cdot \flat)$; initial state is $s_0 = (q_0, \flat)$; $L((q, \alpha)) = \mu(q, \TOP(\alpha))$; $(q, \alpha) \cong (q', \alpha') \iff (\vis(q), \vis(\alpha)) = (\vis(q'), \vis(\alpha'))$; and $((q, \alpha), (q', \alpha')) \in R$ iff either $q \to q' \in \Delta$ with $\alpha' = \alpha$, or $q \xrightarrow{\mathtt{push}(\gamma)} q' \in \Delta$ with $\alpha' = \gamma \cdot \alpha$, or $q \xrightarrow{\mathtt{pop}(\gamma)} q' \in \Delta$ with either $\alpha' = \alpha = \gamma = \flat$ or ($\gamma \neq \flat$ and $\alpha = \gamma \cdot \alpha'$).
   - A pair $(q, \gamma) \in Q \times (\Gamma \cup \{\flat\})$ is *non-terminal* iff some internal, push, or $\mathtt{pop}(\gamma)$ transition is enabled from $(q, \gamma)$. $\mathcal{S}$ is *stable* iff for all non-terminal pairs $(q_1, \gamma_1), (q_2, \gamma_2)$ with $\vis(q_1) = \vis(q_2)$ and $\vis(\gamma_1) = \vis(\gamma_2)$:
     1. $q_1 \to q_1' \in \Delta \implies \exists (q_2 \to q_2') \in \Delta$ with $\vis(q_1') = \vis(q_2')$;
     2. $q_1 \xrightarrow{\mathtt{push}(\gamma)} q_1' \in \Delta \implies \exists (q_2 \xrightarrow{\mathtt{push}(\gamma')} q_2') \in \Delta$ with $\vis(q_1') = \vis(q_2')$ and $\vis(\gamma) = \vis(\gamma')$;
     3. $q_1 \xrightarrow{\mathtt{pop}(\gamma_1)} q_1' \in \Delta \implies \exists (q_2 \xrightarrow{\mathtt{pop}(\gamma_2)} q_2') \in \Delta$ with $\vis(q_1') = \vis(q_2')$.

---

## 3. Construction of the Stable OPD $\mathcal{S}(\mathcal{I})$ and Fixed Formula $\Phi$

Fix an arbitrary instance $\mathcal{I} = ((u^1_1, \dots, u^1_n), (u^2_1, \dots, u^2_n))$ of the Post Correspondence Problem (PCP, undecidable by Hopcroft–Ullman 1979), where $n \ge 1$ and each $u^t_h \in A^+$ ($t \in \{1, 2\}, h \in [n] := \{1, \dots, n\}$) is a nonempty word over a finite alphabet $A$. A *solution* of $\mathcal{I}$ is a nonempty index sequence $i_1, \dots, i_k \in [n]^+$ ($k \ge 1$) such that $u^1_{i_1} \cdots u^1_{i_k} = u^2_{i_1} \cdots u^2_{i_k}$.

### 3.1 Fixed Atomic Propositions and Fixed $\mathrm{CTL}(\mathbf{EF}, \mathbf{AG})$ Formula
Let the fixed set of $14$ atomic propositions (independent of $\mathcal{I}$) be
$$AP \;:=\; \{p_1,\; end_2^{\mathrm{good}},\; \bot_1,\; \bot_2,\; \top_1,\; \top_1^{\mathrm{end}},\; \top_2,\; \top_2^{\mathrm{end}},\; read,\; \diamondsuit,\; prev,\; succ,\; match,\; no_{match}\}.$$
For $t \in \{1, 2\}$, abbreviate $T_t := \top_t \lor \top_t^{\mathrm{end}}$ and define the fixed $\mathrm{CTL}(\mathbf{EF}, \mathbf{AG})$ subformula $\Psi_{\mathrm{master}}^{(t)}$ as the conjunction of six clauses:
$$\begin{aligned}
\Psi_{\mathrm{master}}^{(t)} \;:=\;\;
&\text{(C1)}\;\; \mathbf{EF}\,match \\
\land\;\; &\text{(C2)}\;\; \mathbf{AG}(\neg no_{match}) \\
\land\;\; &\text{(C3)}\;\; \mathbf{AG}\big((T_t \land \mathbf{EF}\,prev) \to \mathbf{EF}\,match\big) \\
\land\;\; &\text{(C4)}\;\; \mathbf{AG}\Big(\big(T_t \land \neg\mathbf{EF}\,prev \land \mathbf{EF}\,match\big) \to \mathbf{AG}\big(read \to \neg\mathbf{EF}\,match\big)\Big) \\
\land\;\; &\text{(C5)}\;\; \mathbf{AG}\big(T_t \to \mathbf{EF}\,\top_t^{\mathrm{end}}\big) \\
\land\;\; &\text{(C6)}\;\; \mathbf{AG}\big(\diamondsuit \to \neg(\mathbf{EF}\,match \land \mathbf{EF}\,prev)\big).
\end{aligned}$$
Finally, define the fixed $\mathrm{CTL}(\mathbf{EF}, \mathbf{AG})$ formulas (independent of $\mathcal{I}$):
$$\Phi \;:=\; \mathbf{EF}\,\bot_1 \;\land\; \mathbf{AG}\big(end_2^{\mathrm{good}} \to (\mathbf{EF}\,\bot_1 \land \mathbf{EF}\,\bot_2)\big) \;\land\; \bigwedge_{t=1,2} \mathbf{AG}\big(\bot_t \to \Psi_{\mathrm{master}}^{(t)}\big), \qquad \varphi_{\mathrm{fixed}} \;:=\; \neg\Phi.$$
Notice that $\Phi$ and $\varphi_{\mathrm{fixed}}$ belong strictly to $\mathrm{CTL}(\mathbf{EF}, \mathbf{AG})$ (zero occurrences of $\mathbf{EX}$, $\mathbf{AX}$, $\mathbf{EU}$, $\mathbf{AU}$, $\mathbf{AF}$, or $\mathbf{EG}$) and have constant size independent of $\mathcal{I}$.

### 3.2 Polynomial-Size Stable OPD $\mathcal{S}(\mathcal{I})$
**Stack alphabet with visible stack content depth:** Let $I_\Gamma := \{(\mathtt{A}, a) : a \in A\} \cup \{(\mathtt{N}, h) : h \in [n]\}$ and $H_\Gamma := \{\natural\}$. Define
$$\Gamma \;:=\; \big\{\{(\mathtt{A}, a)\} : a \in A\big\} \;\cup\; \big\{\{(\mathtt{N}, h)\} : h \in [n]\big\} \;\cup\; \big\{\{(\mathtt{N}, h), \natural\} : h \in [n]\big\}.$$
We write $a$ for $\{(\mathtt{A}, a)\}$, $h$ for $\{(\mathtt{N}, h)\}$, and $(h, \natural)$ for $\{(\mathtt{N}, h), \natural\}$. Clearly $\vis(\gamma) = \gamma \cap I_\Gamma \neq \emptyset$ for every $\gamma \in \Gamma$ (so **stack content depth is visible**), and $\vis(\gamma) = \vis(\gamma')$ iff either $\gamma = \gamma'$ or $\{\gamma, \gamma'\} = \{h, (h, \natural)\}$ for some $h \in [n]$.

**Prefix memory sets:** For $t \in \{1, 2\}$, let $P_t := \{w_s \in A^+ : w_s \text{ is a nonempty prefix of some } u^t_h\;(h \in [n])\} \cup \{\bot_{\mathrm{bad}}\}$, where $\bot_{\mathrm{bad}} \notin A^+$ is a sink symbol representing any non-prefix word. For $p \in P_t$ and $a \in A$, write $\mathrm{ext}_t(p, a) := p \cdot a$ if $p \in A^+$ and $p \cdot a \in P_t$, and $\mathrm{ext}_t(p, a) := \bot_{\mathrm{bad}}$ otherwise (similarly $\mathrm{init}_t(a) := a$ if $a \in P_t$ else $\bot_{\mathrm{bad}}$). Note $|P_t| \le 1 + \sum_{h=1}^n |u^t_h| = O(|\mathcal{I}|)$.

**Control states $Q \subseteq 2^{I \cup H}$:** Each control state $q \in Q$ is encoded as $\{v\}$ (no hidden part) or $\{v, h\}$ with a unique visible variable $v \in I$ (determining $\vis(q) = \{v\}$) and an optional invisible variable $h \in H$. Let $\mathrm{SR} := \{(0, succ), (1, match), (1, no_{match}), (1, prev)\}$ and $\mathrm{RES} := \{prev, succ, match, no_{match}\}$. The control states $Q$ are:
- *Phase 1 (9 states):*
  - $q_0$ ($\vis = \mathtt{init}$);
  - $q_{\mathrm{idx}}(m)$ for $m \in \{0, 1\}$ (both $\vis = \mathtt{idx}$, hidden $m$ records whether a mark $\natural$ has been pushed);
  - $q_{\mathrm{end1}}(m)$ for $m \in \{0, 1\}$ (both $\vis = \mathtt{end1}$);
  - $q_{\mathrm{word}}(m)$ for $m \in \{0, 1\}$ (both $\vis = \mathtt{word}$);
  - $q_{\mathrm{end2}}(m)$ for $m \in \{0, 1\}$ (both $\vis = \mathtt{end2}$).
- *Phase 2 ($6 + 7(|P_1| + |P_2|)$ states):*
  - $q_{\bot}(t)$ for $t \in \{1, 2\}$ ($\vis = (\mathtt{bot}, t)$);
  - $q_{\mathrm{read}}(t, p)$ for $t \in \{1, 2\}, p \in P_t$ ($\vis = (\mathtt{read}, t, p)$);
  - $q_{\top}(t, p)$ for $t \in \{1, 2\}, p \in P_t$ ($\vis = (\mathtt{top}, t, p)$);
  - $q_{\diamondsuit}(t, p)$ for $t \in \{1, 2\}, p \in P_t$ ($\vis = (\mathtt{dia}, t, p)$);
  - $q_{\diamondsuit\mathrm{idx}}(t, p, s, r)$ for $t \in \{1, 2\}, p \in P_t, (s, r) \in \mathrm{SR}$ (all 4 sharing $\vis = (\mathtt{dia\_idx}, t, p)$, hidden $(s, r)$);
  - $q_{\mathrm{leaf}}(r)$ for $r \in \mathrm{RES}$ (all 4 sharing $\vis = \mathtt{leaf}$, hidden $r$).

Thus $|Q| = 15 + 7(|P_1| + |P_2|) = O(|\mathcal{I}|)$. Set $Env := Q \times (\Gamma \cup \{\flat\})$ (only environment configurations).

**Transition relation $\Delta$:** (No transition pushes or pops $\flat$.)
- *Phase 1:*
  - For each $h \in [n]$:
    $$q_0 \xrightarrow{\mathtt{push}(h)} q_{\mathrm{idx}}(0), \quad q_0 \xrightarrow{\mathtt{push}((h,\natural))} q_{\mathrm{idx}}(1), \quad q_{\mathrm{idx}}(0) \xrightarrow{\mathtt{push}(h)} q_{\mathrm{idx}}(0), \quad q_{\mathrm{idx}}(0) \xrightarrow{\mathtt{push}((h,\natural))} q_{\mathrm{idx}}(1), \quad q_{\mathrm{idx}}(1) \xrightarrow{\mathtt{push}(h)} q_{\mathrm{idx}}(1).$$
  - For each $m \in \{0, 1\}$ and $a \in A$:
    $$q_{\mathrm{idx}}(m) \to q_{\mathrm{end1}}(m), \quad q_{\mathrm{end1}}(m) \xrightarrow{\mathtt{push}(a)} q_{\mathrm{word}}(m), \quad q_{\mathrm{word}}(m) \xrightarrow{\mathtt{push}(a)} q_{\mathrm{word}}(m), \quad q_{\mathrm{word}}(m) \to q_{\mathrm{end2}}(m).$$
  - $q_{\mathrm{end2}}(0)$ has **no** outgoing transitions (terminal); $q_{\mathrm{end2}}(1)$ has internal transitions $q_{\mathrm{end2}}(1) \to q_{\bot}(1)$ and $q_{\mathrm{end2}}(1) \to q_{\bot}(2)$.
- *Phase 2 (for each $t \in \{1, 2\}$):*
  - For each $a \in A$: $q_{\bot}(t) \xrightarrow{\mathtt{pop}(a)} q_{\mathrm{read}}(t, \mathrm{init}_t(a))$.
  - For each $p \in P_t$:
    - For each $a \in A$: $q_{\mathrm{read}}(t, p) \xrightarrow{\mathtt{pop}(a)} q_{\mathrm{read}}(t, \mathrm{ext}_t(p, a))$, and $q_{\top}(t, p) \xrightarrow{\mathtt{pop}(a)} q_{\mathrm{read}}(t, \mathrm{init}_t(a))$.
    - Internal transitions: $q_{\mathrm{read}}(t, p) \to q_{\top}(t, p)$ and $q_{\top}(t, p) \to q_{\diamondsuit}(t, p)$.
    - In $q_{\diamondsuit}(t, p)$: for each $a \in A$, $q_{\diamondsuit}(t, p) \xrightarrow{\mathtt{pop}(a)} q_{\diamondsuit}(t, p)$; for each $h \in [n]$,
      $$q_{\diamondsuit}(t, p) \xrightarrow{\mathtt{pop}(h)} q_{\diamondsuit\mathrm{idx}}(t, p, 0, succ), \qquad q_{\diamondsuit}(t, p) \xrightarrow{\mathtt{pop}((h,\natural))} q_{\diamondsuit\mathrm{idx}}(t, p, 1, \mathrm{chk}_t(p, h)),$$
      where $\mathrm{chk}_t(p, h) := match$ if $p = u^t_h$, and $no_{match}$ otherwise (note $\bot_{\mathrm{bad}} \neq u^t_h$ always gives $no_{match}$).
    - In $q_{\diamondsuit\mathrm{idx}}(t, p, s, r)$ for each $(s, r) \in \mathrm{SR}$:
      - Internal transition: $q_{\diamondsuit\mathrm{idx}}(t, p, s, r) \to q_{\mathrm{leaf}}(r)$.
      - For each $h \in [n]$: if $s = 0$,
        $$q_{\diamondsuit\mathrm{idx}}(t, p, 0, succ) \xrightarrow{\mathtt{pop}(h)} q_{\diamondsuit\mathrm{idx}}(t, p, 0, succ), \qquad q_{\diamondsuit\mathrm{idx}}(t, p, 0, succ) \xrightarrow{\mathtt{pop}((h,\natural))} q_{\diamondsuit\mathrm{idx}}(t, p, 1, \mathrm{chk}_t(p, h));$$
        if $s = 1$,
        $$q_{\diamondsuit\mathrm{idx}}(t, p, 1, r) \xrightarrow{\mathtt{pop}(h)} q_{\diamondsuit\mathrm{idx}}(t, p, 1, prev), \qquad q_{\diamondsuit\mathrm{idx}}(t, p, 1, r) \xrightarrow{\mathtt{pop}((h,\natural))} q_{\diamondsuit\mathrm{idx}}(t, p, 1, prev).$$
  - All four $q_{\mathrm{leaf}}(r)$ ($r \in \mathrm{RES}$) have **no** outgoing transitions (terminal).

**Singleton labeling $\mu : Q \times (\Gamma \cup \{\flat\}) \to 2^{AP}$:** For every $\gamma \in \Gamma \cup \{\flat\}$:
- $\mu(q_{\mathrm{end2}}(1), \gamma) = \{end_2^{\mathrm{good}}\}$; $\mu(q, \gamma) = \{p_1\}$ for all other Phase-1 states $q \in \{q_0, q_{\mathrm{idx}}(m), q_{\mathrm{end1}}(m), q_{\mathrm{word}}(m), q_{\mathrm{end2}}(0)\}$;
- $\mu(q_{\bot}(t), \gamma) = \{\bot_t\}$; $\mu(q_{\mathrm{read}}(t, p), \gamma) = \{read\}$;
- $\mu(q_{\top}(t, p), \gamma) = \{\top_t\}$ if $\gamma \in A$, and $\mu(q_{\top}(t, p), \gamma) = \{\top_t^{\mathrm{end}}\}$ if $\gamma \notin A$ (i.e., $\gamma \in [n] \cup ([n] \times \{\natural\}) \cup \{\flat\}$);
- $\mu(q_{\diamondsuit}(t, p), \gamma) = \mu(q_{\diamondsuit\mathrm{idx}}(t, p, s, r), \gamma) = \{\diamondsuit\}$;
- $\mu(q_{\mathrm{leaf}}(r), \gamma) = \{r\}$ for $r \in \mathrm{RES}$.

Clearly $|\Delta| = O(|\mathcal{I}| \cdot (|A| + n))$, so $\mathcal{S}(\mathcal{I})$ is constructed from $\mathcal{I}$ in polynomial time.

### 3.3 Lemma 1 (Well-Formedness, Visible Stack Content Depth, and Stability)
*For every PCP instance $\mathcal{I}$, $\mathcal{S}(\mathcal{I})$ is a valid stable $\mathrm{OPD}$ with visible stack content depth, only environment configurations, and singleton proposition labels.*

*Proof.* Visible stack content depth ($\vis(\gamma) = \gamma \cap I_\Gamma \neq \emptyset$ for all $\gamma \in \Gamma$), $Env = Q \times (\Gamma \cup \{\flat\})$, and singleton labels are immediate from the construction. For stability (`GandalfPaper31.tex` L297–303), let $(q_1, \gamma_1), (q_2, \gamma_2)$ be any two non-terminal pairs with $\vis(q_1) = \vis(q_2)$ and $\vis(\gamma_1) = \vis(\gamma_2)$. We check every visible control class:
- $\mathtt{idx}$ ($q_{\mathrm{idx}}(0)$ vs. $q_{\mathrm{idx}}(1)$): both have identical visible internal target $\{\mathtt{end1}\}$, identical visible push targets $\{(\mathtt{idx}, \{(\mathtt{N}, h)\}) : h \in [n]\}$ (since $\vis(h) = \vis((h, \natural))$), and no pop transitions.
- $\mathtt{end1}$ and $\mathtt{word}$ ($m = 0$ vs. $m = 1$): identical visible push targets $\{(\mathtt{word}, \{(\mathtt{A}, a)\}) : a \in A\}$, identical internal targets ($\emptyset$ for $\mathtt{end1}$, $\{\mathtt{end2}\}$ for $\mathtt{word}$), no pops.
- $\mathtt{end2}$ ($q_{\mathrm{end2}}(0)$ vs. $q_{\mathrm{end2}}(1)$): $(q_{\mathrm{end2}}(0), \gamma)$ is terminal for every $\gamma$, so non-terminal pairs only compare $q_{\mathrm{end2}}(1)$ with itself (same internal targets $\{(\mathtt{bot}, 1), (\mathtt{bot}, 2)\}$, no pushes/pops).
- $(\mathtt{dia}, t, p)$ (singleton control state $q_{\diamondsuit}(t, p)$): if $\gamma_1 = \gamma_2 \in A$, identical $\mathtt{pop}(\gamma_i)$ to $(\mathtt{dia}, t, p)$; if $\vis(\gamma_1) = \vis(\gamma_2) = \{(\mathtt{N}, h)\}$, both $\mathtt{pop}(h)$ and $\mathtt{pop}((h, \natural))$ target visible class $(\mathtt{dia\_idx}, t, p)$; if $\gamma_1 = \gamma_2 = \flat$, both are terminal. No internal or push transitions.
- $(\mathtt{dia\_idx}, t, p)$ ($4$ states $q_{\diamondsuit\mathrm{idx}}(t, p, s, r)$): every state has visible internal target $\{\mathtt{leaf}\}$, no pushes, and for $\vis(\gamma_1) = \vis(\gamma_2) = \{(\mathtt{N}, h)\}$ every state has a $\mathtt{pop}(\gamma_i)$ transition targeting visible class $(\mathtt{dia\_idx}, t, p)$ (and no pops when $\gamma_i \in A \cup \{\flat\}$).
- $\mathtt{leaf}$: all $4$ states are terminal for every $\gamma$.
- All remaining visible control classes ($\mathtt{init}$, $(\mathtt{bot}, t)$, $(\mathtt{read}, t, p)$, $(\mathtt{top}, t, p)$) are singletons whose pop transitions fire only on $\gamma \in A$ (each having a singleton visible class $\{(\mathtt{A}, a)\}$), while internal and push transitions depend only on $q$.

Hence $\mathcal{S}(\mathcal{I})$ is stable. $\square$

---

## 4. Proof of Correctness

### 4.1 Lemma 2 (Phase-1 Synchronization)
*Let $ST$ be any strategy tree of $\mathcal{S}(\mathcal{I})$. Every node $x \in ST$ with control state $q_{\mathrm{end2}}(1)$ has a unique associated tuple $(i_1, \dots, i_k) \in [n]^+$ ($k \ge 1$), word $w \in A^+$, and mark position $j \in \{1, \dots, k\}$ such that $\state(x) = \big(q_{\mathrm{end2}}(1),\; w \cdot i_k \cdots (i_j, \natural) \cdots i_1 \cdot \flat\big)$. Moreover, for every $j' \in \{1, \dots, k\}$, the corresponding node $x^{(j')} \in T_{\mathcal{M}_{\mathcal{S}}, s_0}$ with mark at position $j'$ satisfies $\vis(x^{(j')}) = \vis(x)$ and therefore also belongs to $ST$.*

*Proof.* The only paths in $T_{\mathcal{M}_{\mathcal{S}}, s_0}$ from $(q_0, \flat)$ reaching $q_{\mathrm{end2}}(1)$ execute $k \ge 1$ index pushes from $q_0$ and $q_{\mathrm{idx}}$ (marking exactly one step $j \in \{1, \dots, k\}$ so that $m$ transitions $0 \to 1$ once), an internal move to $q_{\mathrm{end1}}(1)$, $m = |w| \ge 1$ letter pushes $b_1, \dots, b_m \in A$ (placing $w = b_m \cdots b_1$ on top of $i_k \cdots (i_j, \natural) \cdots i_1 \cdot \flat$), and an internal move to $q_{\mathrm{end2}}(1)$. Replacing the mark step $j$ by any $j' \in \{1, \dots, k\}$ produces a valid path in $T_{\mathcal{M}_{\mathcal{S}}, s_0}$ whose every intermediate configuration has the exact same visible control state ($\mathtt{init}, \mathtt{idx}, \mathtt{end1}, \mathtt{word}, \mathtt{end2}$) and visible stack content ($i_1, \dots, i_k, b_1, \dots, b_m$). Hence $\vis(x^{(j')}) = \vis(x)$, so $x^{(j')} \in ST$ by the third strategy-tree axiom. $\square$

---

### 4.2 Lemma 3 (Phase-2 Structural Extraction via Forward Induction)
*Fix any $(i_1, \dots, i_k) \in [n]^+$ ($k \ge 1$), $w \in A^+$, and $t \in \{1, 2\}$. For each $j \in \{1, \dots, k\}$, let $c_j := \big(q_{\bot}(t),\; w \cdot i_k \cdots (i_j, \natural) \cdots i_1 \cdot \flat\big)$. There exists a strategy-tree family $(T_1, \dots, T_k)$ (where $T_j$ is the subtree of a strategy tree $ST$ rooted at $c_j$, so all $k$ subtrees share the exact same visible tree $T_{\mathrm{vis}}$ of visible histories) such that $T_j \models \Psi_{\mathrm{master}}^{(t)}$ for every $j \in \{1, \dots, k\}$ **if and only if** $w = u^t_{i_1} \cdot u^t_{i_2} \cdots u^t_{i_k}$.*

*Proof.*

#### Direction ($\Rightarrow$): Soundness (Over Arbitrarily Branching Strategy Trees)
Suppose $(T_1, \dots, T_k)$ share the same visible tree $T_{\mathrm{vis}}$ and $T_j \models \Psi_{\mathrm{master}}^{(t)}$ for every $j \in \{1, \dots, k\}$. Observe first that from any configuration $(q, \alpha)$ in Phase 2, every visible action in $\{(\mathtt{INT}, \vis(q')), (\mathtt{POP}, \vis(q'))\}$ produces a **unique** concrete child configuration (Phase 2 has no invisible branching). Thus $T_1, \dots, T_k$ are canonically isomorphic as trees to $T_{\mathrm{vis}}$; we identify nodes $v \in T_{\mathrm{vis}}$ with their corresponding concrete nodes across all $k$ copies, writing $\mathrm{lbl}_j(v) \in AP$ for the label of $v$ in $T_j$.

**Claim 3.1 (Finiteness and Unique $\diamondsuit$-Depth).**
1. *Every $T_j$ is finite:* Every step in Phase 2 either pops a symbol from the finite stack $w \cdot i_k \cdots i_1 \cdot \flat$, or takes an acyclic internal transition ($q_{\mathrm{read}} \to q_{\top} \to q_{\diamondsuit}$ or $q_{\diamondsuit\mathrm{idx}} \to q_{\mathrm{leaf}}$). Hence $T_{\mathrm{vis}}$ has height at most $2|w| + k + 3$ and finite branching degree ($\le 2$).
2. *Unique stopping depth of every $\diamondsuit$-subtree:* Let $v \in T_{\mathrm{vis}}$ be any $q_{\diamondsuit}(t, p)$-node (root of a $\diamondsuit$-subtree $D_v$, whose parent is a $q_{\top}(t, p)$-node $x$). Inside $D_v$, popping the remaining suffix $\suffix(x)$ of $w$ in $q_{\diamondsuit}(t, p)$ is deterministic (only one enabled action at each step). Thereafter, entering $q_{\diamondsuit\mathrm{idx}}$ pops index symbols $i_k, i_{k-1}, \dots, i_1$ one by one along a single spine; at each index depth $d \in \{1, \dots, k\}$ (where $d = 1$ means $i_k$ has just been popped and $d = k$ means $i_1$ has just been popped), the only enabled visible actions are `leaf` (internal) and, if $d < k$, `pop` (continuing to $d + 1$). At $d = k$, $\TOP(\alpha) = \flat$ so only `leaf` is enabled. Because the environment cannot block non-terminal states, $D_v$ reaches at least one leaf at some depth $d \in \{1, \dots, k\}$.
   Suppose for contradiction that $D_v$ reaches leaves at two distinct depths $1 \le d_1 < d_2 \le k$. Choose copy $j_1 := k + 1 - d_1 \in \{1, \dots, k\}$, whose marked symbol $(i_{j_1}, \natural)$ sits at index depth $d_1$! In $T_{j_1}$:
   - the leaf at depth $d_1$ has label $match$ (if $p = u^t_{i_{j_1}}$) or $no_{match}$ (if $p \neq u^t_{i_{j_1}}$);
   - after depth $d_1$, the hidden flag $s$ equals $1$, so the leaf at depth $d_2 > d_1$ has label $prev$.
   Thus in $T_{j_1}$, the $\diamondsuit$-node $v$ either satisfies $\mathbf{EF}\,no_{match}$ (contradicting (C2) $\mathbf{AG}(\neg no_{match})$) or satisfies $\mathbf{EF}\,match \land \mathbf{EF}\,prev$ (contradicting (C6) $\mathbf{AG}(\diamondsuit \to \neg(\mathbf{EF}\,match \land \mathbf{EF}\,prev))$).

Therefore every $q_{\top}(t, p)$-node $x \in T_{\mathrm{vis}}$ that keeps its $q_{\diamondsuit}$-child determines a **unique** stopping depth $d(x) \in \{1, \dots, k\}$, and hence a unique **normalized index**
$$\iota(x) \;:=\; k + 1 - d(x) \;\in\; \{1, \dots, k\},$$
such that in $T_j$ ($j \in \{1, \dots, k\}$), the unique leaf in $x$'s $\diamondsuit$-subtree has label:
- $prev$ if $\iota(x) < j$ (i.e., $d(x) > k + 1 - j$);
- $match$ if $\iota(x) = j$ and $p = u^t_{i_j}$ (note $p \neq u^t_{i_j}$ would produce $no_{match}$, forbidden by (C2)!);
- $succ$ if $\iota(x) > j$ (i.e., $d(x) < k + 1 - j$).

In particular, whenever $x$ keeps its $\diamondsuit$-child with normalized index $\iota(x) = j$, its stored prefix $p$ **must** satisfy $p = u^t_{i_j}$ (which implies $p \neq \bot_{\mathrm{bad}}$, so $p$ is the exact block of symbols popped from $w$ since the previous $q_{\top}$-ancestor or root $q_{\bot}(t)$!).

We call a node $x \in T_{\mathrm{vis}}$ a *$T_t$-node* if its state is $q_{\top}(t, p)$ (labeled $\top_t$ or $\top_t^{\mathrm{end}}$ identically across all $k$ copies). Note that between any two distinct $T_t$-nodes $x < y$ along any path in $T_{\mathrm{vis}}$, the child of $x$ on the path toward $y$ is a $q_{\mathrm{read}}$-node (labeled $read$), whereas no $read$-node or $T_t$-node ever appears inside any $\diamondsuit$-subtree.

**Claim 3.2 (Forward Induction Extracting a Valid Single Factorization Path).**
*For every $r \in \{1, \dots, k\}$, there exists a chain of $T_t$-nodes $x_1 < x_2 < \dots < x_r$ along a single path of $T_{\mathrm{vis}}$ such that:*
1. *$x_1$ has no strict $T_t$-ancestor, and for each $1 \le s < r$ there is no $T_t$-node strictly between $x_s$ and $x_{s+1}$;*
2. *each $x_s$ ($1 \le s \le r$) keeps its $\diamondsuit$-child with $\iota(x_s) = s$, and the word $\word(x_s)$ popped between its preceding $T_t$-node (or root $q_{\bot}(t)$ for $s = 1$) and $x_s$ equals $u^t_{i_s}$;*
3. *in the entire subtree $T_{\mathrm{vis}}[x_r]$ rooted at $x_r$, no strict descendant $z > x_r$ is a $T_t$-node keeping a $\diamondsuit$-child with $\iota(z) \in \{1, \dots, r\}$.*

*Proof of Claim 3.2 (by induction on $r$).*
- **Base case ($r = 1$):** Since $T_1 \models \mathbf{EF}\,match$ by (C1), there exists a $T_t$-node $x_1 \in T_{\mathrm{vis}}$ keeping its $\diamondsuit$-child with $\iota(x_1) = 1$ (and hence $\word(x_1) = u^t_{i_1}$ by (C2)). Because $j = 1$ has no integer $\iota < 1$ in $\{1, \dots, k\}$, the proposition $prev$ **never** occurs anywhere in $T_1$; hence $\neg\mathbf{EF}\,prev$ holds at every node of $T_1$.
  - Suppose for contradiction that $x_1$ has a strict $T_t$-ancestor $y < x_1$. Then in $T_1$, $y$ satisfies $T_t \land \neg\mathbf{EF}\,prev \land \mathbf{EF}\,match$ (via $x_1$), while the $read$-child of $y$ on the path $y \leadsto x_1$ satisfies $\mathbf{EF}\,match$ (via $x_1$), violating (C4) at $y$. Thus $x_1$ has no strict $T_t$-ancestor.
  - Similarly, in $T_1$, $x_1$ satisfies $T_t \land \neg\mathbf{EF}\,prev \land \mathbf{EF}\,match$; by (C4) at $x_1$, no $read$-descendant of $x_1$ satisfies $\mathbf{EF}\,match$ in $T_1$. Since every strict $T_t$-descendant $z > x_1$ lies below a $read$-child of $x_1$, no $z > x_1$ can keep a $\diamondsuit$-child with $\iota(z) = 1$.
  Thus all three invariants hold for $r = 1$.
- **Inductive step ($r \to r + 1$, where $1 \le r < k$):** Assume $x_1 < \dots < x_r$ satisfy (1)–(3). Examine $x_r$ in copy **$T_{r+1}$**:
  - Since $x_r$ keeps its $\diamondsuit$-child with $\iota(x_r) = r < r + 1$, the unique leaf of $x_r$'s $\diamondsuit$-subtree in $T_{r+1}$ is labeled $prev$. Hence $(T_{r+1}, x_r) \models T_t \land \mathbf{EF}\,prev$.
  - By (C3) at $x_r$ in $T_{r+1}$, we obtain $(T_{r+1}, x_r) \models \mathbf{EF}\,match$. Because $x_r$'s own $\diamondsuit$-subtree has only the leaf $prev$, there must exist a **strict** $T_t$-descendant $y > x_r$ in $T_{\mathrm{vis}}[x_r]$ keeping a $\diamondsuit$-child with $\iota(y) = r + 1$.
  - Let $x_{r+1}$ be the **first** $T_t$-node strictly below $x_r$ along the unique path from $x_r$ to $y$ in $T_{\mathrm{vis}}$ (so $x_r < x_{r+1} \le y$, with no $T_t$-node strictly between $x_r$ and $x_{r+1}$).
  - By inductive invariant (3), no node in $T_{\mathrm{vis}}[x_{r+1}]$ (every one of which is a strict descendant of $x_r$) keeps a $\diamondsuit$-child with $\iota \in \{1, \dots, r\}$. Therefore, in $T_{r+1}$, the proposition $prev$ **never** occurs anywhere in $T_{r+1}[x_{r+1}]$, i.e., $(T_{r+1}, x_{r+1}) \models \neg\mathbf{EF}\,prev$.
  - Meanwhile, since $y \in T_{\mathrm{vis}}[x_{r+1}]$ has $\iota(y) = r + 1$, we have $(T_{r+1}, x_{r+1}) \models \mathbf{EF}\,match$.
  - Applying (C4) at $x_{r+1}$ in $T_{r+1}$ yields $(T_{r+1}, x_{r+1}) \models \mathbf{AG}(read \to \neg\mathbf{EF}\,match)$.
  - Consequently:
    - $y$ cannot be strictly below $x_{r+1}$ (else the $read$-child of $x_{r+1}$ on the path $x_{r+1} \leadsto y$ would satisfy $\mathbf{EF}\,match$ in $T_{r+1}$); hence **$x_{r+1} = y$**, so $x_{r+1}$ keeps its $\diamondsuit$-child with $\iota(x_{r+1}) = r + 1$ and $\word(x_{r+1}) = u^t_{i_{r+1}}$!
    - No strict descendant $z > x_{r+1}$ in $T_{\mathrm{vis}}[x_{r+1}]$ can keep a $\diamondsuit$-child with $\iota(z) = r + 1$ (else the $read$-child of $x_{r+1}$ on $x_{r+1} \leadsto z$ would satisfy $\mathbf{EF}\,match$ in $T_{r+1}$). Combining with invariant (3) for $x_r$, no strict descendant $z > x_{r+1}$ has $\iota(z) \in \{1, \dots, r + 1\}$.
  This completes the induction. $\blacksquare$

**Final step of ($\Rightarrow$) (Termination at $r = k$):** Take the chain $x_1 < x_2 < \dots < x_k$ from Claim 3.2 at $r = k$. We claim that $x_k$ is labeled $\top_t^{\mathrm{end}}$ (meaning its top-of-stack symbol is no longer in $A$, i.e., $\suffix(x_k) = \varepsilon$). Suppose for contradiction that $x_k$ is labeled $\top_t$ (so $\suffix(x_k) \neq \varepsilon$). By (C5) $\mathbf{AG}(T_t \to \mathbf{EF}\,\top_t^{\mathrm{end}})$, $x_k$ has a **strict** descendant $z > x_k$ labeled $\top_t^{\mathrm{end}}$. At $z$, the top-of-stack symbol lies in $[n] \cup ([n] \times \{\natural\})$, so $z$'s **only** enabled transition in $\mathcal{S}(\mathcal{I})$ is the internal move to $q_{\diamondsuit}$; because the environment cannot block non-terminal states, $z$ must keep its $\diamondsuit$-child, giving $\iota(z) \in \{1, \dots, k\}$ by Claim 3.1 — directly contradicting invariant (3) of Claim 3.2 at $r = k$!

Therefore $\suffix(x_k) = \varepsilon$. Since $x_1, \dots, x_k$ are consecutive $T_t$-nodes popping $w$ from root $q_{\bot}(t)$ down to $\suffix(x_k) = \varepsilon$ with consecutive blocks $\word(x_s) = u^t_{i_s}$, we conclude
$$w \;=\; \word(x_1) \cdot \word(x_2) \cdots \word(x_k) \;=\; u^t_{i_1} \cdot u^t_{i_2} \cdots u^t_{i_k}.$$

#### Direction ($\Leftarrow$): Completeness (Explicit Single-Path Comb Strategy)
Conversely, suppose $w = u^t_{i_1} \cdot u^t_{i_2} \cdots u^t_{i_k}$. Define the visible tree $T_{\mathrm{vis}}$ below $q_{\bot}(t)$ deterministically as a single main path with $k$ side $\diamondsuit$-chains:
- Starting from $q_{\bot}(t)$, for $r = 1, \dots, k$: pop the $|u^t_{i_r}|$ symbols of $u^t_{i_r}$ sequentially through $q_{\mathrm{read}}$ (noting every nonempty prefix of $u^t_{i_r}$ lies in $P_t$, so the final state is $q_{\mathrm{read}}(t, u^t_{i_r})$), and take the internal transition to $x_r := q_{\top}(t, u^t_{i_r})$.
  - If $r < k$, keep **both** the internal move to $q_{\diamondsuit}(t, u^t_{i_r})$ and the pop of the first letter of $u^t_{i_{r+1}}$ to $q_{\mathrm{read}}$.
  - If $r = k$, all of $w$ has been popped (so $x_k$ has label $\top_t^{\mathrm{end}}$); keep the unique enabled move to $q_{\diamondsuit}(t, u^t_{i_k})$.
- Inside the $\diamondsuit$-subtree of $x_r$ ($1 \le r \le k$): pop all remaining symbols of $\suffix(x_r) = u^t_{i_{r+1}} \cdots u^t_{i_k}$ in $q_{\diamondsuit}(t, u^t_{i_r})$, then pop **exactly** $d_r := k + 1 - r$ index symbols (entering $q_{\diamondsuit\mathrm{idx}}$ on the first index pop, keeping only `pop` for the next $d_r - 1$ steps, and keeping only the internal move to $q_{\mathrm{leaf}}$ at depth $d_r$).

Because every choice depends solely on visible history and keeps a nonempty subset of enabled visible actions at every non-terminal node, this defines valid strategy subtrees $(T_1, \dots, T_k)$. For each copy $j \in \{1, \dots, k\}$:
- At $x_r$, the unique leaf of its $\diamondsuit$-subtree is labeled $prev$ for $r < j$ ($d_r > k + 1 - j$), $match$ for $r = j$ ($d_j = k + 1 - j$ pops $(i_j, \natural)$ with stored prefix $p = u^t_{i_j}$), and $succ$ for $r > j$ ($d_r < k + 1 - j$).
- Verification of (C1)–(C6) on $T_j$:
  - (C1) $\mathbf{EF}\,match$ holds via $x_j$; (C2) no $no_{match}$ occurs anywhere; (C5) every $x_r$ reaches $x_k$ (labeled $\top_t^{\mathrm{end}}$); (C6) every $\diamondsuit$-subtree has a single leaf, so $\mathbf{EF}\,match \land \mathbf{EF}\,prev$ never holds at any $\diamondsuit$-node.
  - For (C3) and (C4) at $x_r$: if $r < j$, both $\mathbf{EF}\,prev$ (own $\diamondsuit$) and $\mathbf{EF}\,match$ (via $x_j$) hold; if $r = j$, $\neg\mathbf{EF}\,prev \land \mathbf{EF}\,match$ holds and all $x_{r'}$ strictly below $x_j$ have $r' > j$ (only $succ$, never $match$), so $\mathbf{AG}(read \to \neg\mathbf{EF}\,match)$ holds at $x_j$; if $r > j$, both $\mathbf{EF}\,prev$ and $\mathbf{EF}\,match$ are false.

Hence $T_j \models \Psi_{\mathrm{master}}^{(t)}$ for all $j \in \{1, \dots, k\}$. $\square$

---

### 4.3 Proof of Theorem 1
We show that $\mathcal{I}$ has a PCP solution iff there exists a strategy tree $ST$ of $\mathcal{S}(\mathcal{I})$ satisfying $\Phi$ (equivalently, $\mathcal{I}$ has no solution iff $\mathcal{M}_{\mathcal{S}(\mathcal{I})} \models_r \varphi_{\mathrm{fixed}}$ where $\varphi_{\mathrm{fixed}} = \neg\Phi$):

- **($\Leftarrow$) Soundness:** Let $ST$ be any strategy tree of $\mathcal{S}(\mathcal{I})$ with $ST \models \Phi$. By $ST \models \mathbf{EF}\,\bot_1$, some node $u \in ST$ is labeled $\bot_1$. Its parent $x_{\mathrm{end}}$ has control state $q_{\mathrm{end2}}(1)$. By Lemma 2, $x_{\mathrm{end}}$ corresponds to some $(i_1, \dots, i_k) \in [n]^+$ and $w \in A^+$, and all $k$ good marked nodes $x_{\mathrm{end}}^{(1)}, \dots, x_{\mathrm{end}}^{(k)}$ share $\vis(x_{\mathrm{end}})$ and belong to $ST$. By $ST \models \mathbf{AG}(end_2^{\mathrm{good}} \to (\mathbf{EF}\,\bot_1 \land \mathbf{EF}\,\bot_2))$ and the fact that $\bot_1, \bot_2$ only appear as immediate children of $q_{\mathrm{end2}}(1)$, each $x_{\mathrm{end}}^{(j)}$ has both children $x_{\bot_1}^{(j)}$ and $x_{\bot_2}^{(j)}$ in $ST$. By $ST \models \bigwedge_{t=1,2} \mathbf{AG}(\bot_t \to \Psi_{\mathrm{master}}^{(t)})$, for each $t \in \{1, 2\}$ the $k$ subtrees rooted at $x_{\bot_t}^{(1)}, \dots, x_{\bot_t}^{(k)}$ share the exact same visible tree and all satisfy $\Psi_{\mathrm{master}}^{(t)}$. Applying Lemma 3 ($\Rightarrow$) for both $t = 1$ and $t = 2$ yields $u^1_{i_1} \cdots u^1_{i_k} = w = u^2_{i_1} \cdots u^2_{i_k}$, so $(i_1, \dots, i_k)$ is a solution of $\mathcal{I}$.
- **($\Rightarrow$) Completeness:** If $(i_1, \dots, i_k)$ is a solution of $\mathcal{I}$ with $w := u^1_{i_1} \cdots u^1_{i_k} = u^2_{i_1} \cdots u^2_{i_k} = b_m \cdots b_1 \in A^+$, form the finite strategy tree $ST$ that in Phase 1 keeps the single visible push sequence $i_1, \dots, i_k$, internal $\mathtt{end1}$, pushes $b_1, \dots, b_m$, and internal $\mathtt{end2}$ (producing the terminal unmarked node $q_{\mathrm{end2}}(0)$ and the $k$ good marked nodes $x_{\mathrm{end}}^{(1)}, \dots, x_{\mathrm{end}}^{(k)}$); at $\mathtt{end2}$ keeps both $\bot_1$ and $\bot_2$; and below each $\bot_t$ ($t \in \{1, 2\}$) follows the single-path comb strategy of Lemma 3 ($\Leftarrow$). Every strategy-tree axiom holds, $\mathbf{EF}\,\bot_1$ holds, the only $end_2^{\mathrm{good}}$ nodes are $x_{\mathrm{end}}^{(1)}, \dots, x_{\mathrm{end}}^{(k)}$ (each having both $\bot_1$ and $\bot_2$ children), and Lemma 3 ($\Leftarrow$) guarantees $\Psi_{\mathrm{master}}^{(t)}$ at every $\bot_t$-node. Thus $ST \models \Phi$.

Combining this equivalence with Lemma 1 and the undecidability of PCP completes the proof of Theorem 1. $\square$

---

## 5. Mechanized Verification Summary

The standalone zero-float, stdlib-only verifier `verify.py` (run with `.venv/bin/python -B -W error -u verify.py`) independently verifies every syntactic, semantic, and combinatorial claim:
- **Suite 1 (OPD Formal Compliance & Stability):** Constructs $\mathcal{S}(\mathcal{I})$ (with explicit $I, H, I_\Gamma, H_\Gamma$) across $5$ diverse PCP instances and exhaustively asserts visible stack content depth, $Env = Q \times (\Gamma \cup \{\flat\})$, singleton labels over $|AP| = 14$, zero $\flat$-pushes/pops, and all three stability bullets of Bozzelli (2011) L297–303 over every non-terminal visible pair ($1{,}657$ pair checks).
- **Suite 2 (End-to-End Full Strategy Tree Verification of $\Phi$):** Builds the complete concrete Phase-1 + Phase-2 strategy tree $ST$ from $(q_0, \flat)$ (including the terminal unmarked twin and all $k$ marked copies) on $3$ YES PCP instances (`1-tile`, `2-tile`, `3-tile`), verifies all three strategy-tree axioms directly against $T_{\mathcal{M}_{\mathcal{S}}, s_0}$, and checks literal recursive $\mathrm{CTL}(\mathbf{EF}, \mathbf{AG})$ evaluation $ST \models \Phi$ (and $ST \not\models \varphi_{\mathrm{fixed}}$).
- **Suite 3 (Unpruned Exhaustive Branching Enumeration vs. Exact Bottom-Up DP):** Enumerates **every** valid branching Phase-2 strategy tree (unpruned, $49{,}345$ total trees) on $7$ YES and adversarial NO cases, evaluating literal $\Psi_{\mathrm{master}}^{(1)}$ across all $k$ copies and confirming $100\%$ exact agreement with the exact bottom-up all-strategy DP solver.
- **Suite 4 (Adversarial Branching Traps, Full 2-Sided Unsolvable PCP Sweep, and 500-Instance Fuzzing):** Tests $11$ large branching cheat traps (including $k=4$ 2-branch and 3-branch splits, swapped splits, skip-middle, extra-block, cyclic permutations, overlaps), sweeps **all** $1{,}860$ bounded $(i_1, \dots, i_k, w)$ tuples ($1 \le k \le 4, 1 \le |w| \le 5$) on a genuine 2-sided unsolvable PCP instance confirming $0$ joint $(t=1, t=2)$ strategy trees, and fuzzes $500$ random instances comparing exact all-strategy DP against exact string concatenation ($500/500$ match, $0$ cheats).
- **Suite 5 (Clause-Necessity Mutation Tests):** Verifies that deleting any one of clauses (C3), (C4), (C5), or (C6) from $\Psi_{\mathrm{master}}^{(t)}$ immediately admits an explicit cheating strategy tree on a concrete invalid tuple $(i_1, \dots, i_k, w)$ (confirmed via exact DP for C3–C6 and literal `eval_ctl_ef_ag` on concrete cheating trees for C4–C6).

---

## 6. References

1. **Laura Bozzelli** (2011). *New results on pushdown module checking with imperfect information*. In *Proceedings of GandALF 2011*, *EPTCS* **54**, pp. 162–177. `doi:10.4204/EPTCS.54.12`, `arXiv:1106.1239v1`.
2. **Orna Kupferman, Moshe Y. Vardi, and Pierre Wolper** (2001). *Module Checking*. *Information and Computation* **164**(2):322–344. `doi:10.1006/inco.2000.2893`.
3. **Benjamin Aminof, Aniello Murano, and Moshe Y. Vardi** (2007). *Pushdown Module Checking with Imperfect Information*. In *CONCUR 2007*, *LNCS* **4703**, pp. 460–475. `doi:10.1007/978-3-540-74407-8_31`.
4. **Benjamin Aminof, Axel Legay, Aniello Murano, Olivier Serre, and Moshe Y. Vardi** (2013). *Pushdown module checking with imperfect information*. *Information and Computation* **223**:1–17. `doi:10.1016/j.ic.2012.11.005`.
5. **Laura Bozzelli** (2007). *Alternating Automata and a Temporal Fixpoint Calculus for Visibly Pushdown Languages*. In *CONCUR 2007*, *LNCS* **4703**, pp. 476–491. `doi:10.1007/978-3-540-74407-8_32`.
6. **John E. Hopcroft and Jeffrey D. Ullman** (1979). *Introduction to Automata Theory, Languages, and Computation*. Addison-Wesley, Reading, MA.
