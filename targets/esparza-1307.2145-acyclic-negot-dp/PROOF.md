# Proof: Soundness of Acyclic Negotiations Is $\mathrm{DP}$-Complete

## Theorem

**Theorem 1.** The soundness problem for acyclic (non-deterministic) negotiations (`arXiv:1307.2145`, `thm:complexity`; `arXiv:1612.07912`, `analysis.tex` L119–120) is **$\mathrm{DP}$-complete** (closing the prior `co-NP-hard and in DP` gap).

*(Here $\mathrm{DP} := \{L_1 \cap L_2 : L_1 \in \mathrm{NP},\, L_2 \in \mathrm{co\text{-}NP}\}$, introduced by Papadimitriou & Yannakakis 1982.)*

---

## Membership in $\mathrm{DP}$

Because $\mathcal{N}$ is acyclic, its atoms admit a strict topological ordering, so no occurrence sequence executes any atom more than once; hence every initial occurrence sequence has length at most $|N|$ and there are no infinite runs (no livelocks). Therefore:
- Condition **(a)** ("every atom $n \in N$ is enabled at some reachable marking") is in $\mathrm{NP}$: guess one enabling sequence of length $\le |N|$ for each $n \in N$ and verify all $|N|$ sequences in polynomial time.
- Condition **(b)** ("every initial occurrence sequence extends to a large step", equivalently "no reachable marking other than $\mathbf{x}_f$ is a deadlock") is in $\mathrm{co\text{-}NP}$: its complement guesses one initial occurrence sequence of length $\le |N|$ and checks that it ends in a marking $\mathbf{x} \neq \mathbf{x}_f$ enabling no atom.

Hence soundness is the intersection of an $\mathrm{NP}$ language and a $\mathrm{co\text{-}NP}$ language, so it lies in $\mathrm{DP}$.

---

## $\mathrm{DP}$-Hardness (Reduction from `SAT-UNSAT`)

Let $(\varphi_1, \varphi_2)$ be an instance of the canonical $\mathrm{DP}$-complete problem **`SAT-UNSAT`** (Papadimitriou & Yannakakis 1982): given two CNF Boolean formulas $\varphi_1, \varphi_2$ (e.g., 3-CNF; the reduction works unchanged for arbitrary CNF), decide whether $\varphi_1 \in \mathrm{SAT}$ and $\varphi_2 \in \mathrm{UNSAT}$.

### Step 1: Preprocessing (Polynomial Time)

1. In each formula, delete every tautological clause (containing both a variable and its negation) and remove duplicate literals within each clause.
2. If $\varphi_1$ contains an empty clause, or if $\varphi_2$ has no remaining clauses (hence is trivially satisfiable), then $(\varphi_1, \varphi_2) \notin \mathrm{SAT\text{-}UNSAT}$; output the fixed 3-atom unsound acyclic negotiation $\mathcal{N}_{\mathrm{NO}}$ with two agents $\{p, q\}$, atoms $\{n_0, n_{\mathrm{dead}}, n_f\}$, parties $P_n = \{p, q\}$ and single outcome $R_n = \{\mathtt{ok}\}$ for every atom, $\mathrm{next}(n_0, p, \mathtt{ok}) = \{n_{\mathrm{dead}}, n_f\}$, $\mathrm{next}(n_0, q, \mathtt{ok}) = \{n_f\}$, $\mathrm{next}(n_{\mathrm{dead}}, a, \mathtt{ok}) = \{n_f\}$ and $\mathrm{next}(n_f, a, \mathtt{ok}) = \emptyset$ for $a \in \{p, q\}$. This satisfies all negotiation axioms (including $\mathrm{next}(n, a, r) = \emptyset \iff n = n_f$ and Property (3): every atom lies on a directed $n_0 \to \cdots \to n_f$ path), is acyclic, has a single outcome at $n_0$, and is unsound because $n_{\mathrm{dead}}$ is never enabled (after $n_0$, agent $q$ is only at $\{n_f\}$, failing Condition (a)).
3. Otherwise, if $\varphi_1$ has no remaining clauses (hence is trivially satisfiable), replace $\varphi_1$ by the fixed satisfiable 1-clause formula $(x_1)$; if $\varphi_2$ contains an empty clause (hence is trivially unsatisfiable), replace $\varphi_2$ by the fixed unsatisfiable 2-clause formula $(y_1) \wedge (\neg y_1)$.
4. Relabel and restrict to the variables that actually occur in at least one remaining clause of $\varphi_1$ (resp. $\varphi_2$).

Now $\varphi_1$ has variables $x_1, \dots, x_{n_1}$ and clauses $c_1, \dots, c_{m_1}$ ($n_1, m_1 \ge 1$), and $\varphi_2$ has variables $y_1, \dots, y_{n_2}$ and clauses $d_1, \dots, d_{m_2}$ ($n_2, m_2 \ge 1$); every clause is a non-empty, non-tautological disjunction of distinct literals, and every variable occurs in at least one clause. Replacing $\varphi_1, \varphi_2$ preserves membership in $\mathrm{SAT\text{-}UNSAT}$.

### Step 2: Construction of the Acyclic Negotiation $\mathcal{N}(\varphi_1, \varphi_2)$

For each $i \in [n_1]$, let $\mathrm{cl}_1(i) := \{j \in [m_1] : x_i \text{ or } \neg x_i \text{ occurs in } c_j\}$ (non-empty by Step 1). Define:

- **Agents ($\mathcal{A}$):**
  - Branch 1: copy agents $X_{i, j}$ for each $i \in [n_1]$ and $j \in \mathrm{cl}_1(i)$; clause agents $C_1, \dots, C_{m_1}$; and judge $J_1$.
  - Branch 2: variable agents $Y_1, \dots, Y_{n_2}$; and judge $J_2$.
  (Total $|\mathcal{A}| = \sum_{j=1}^{m_1} |c_j| + m_1 + 1 + n_2 + 1 = O(|\varphi_1| + |\varphi_2|)$, and $|N| = 2 + n_1 + \sum_{j=1}^{m_1} |c_j| + 1 + n_2 + m_2 = O(|\varphi_1| + |\varphi_2|)$.)

- **Atoms ($N$), organized in 5 strictly ordered layers:**
  - *Layer 0:* initial atom $n_0$ with parties $P_{n_0} = \mathcal{A}$ and outcomes $R_{n_0} = \{\mathtt{sat\_check}, \mathtt{unsat\_check}\}$.
  - *Layer 1:*
    - for each $i \in [n_1]$, atom $\mathit{Set\_x}_i$ with parties $P_{\mathit{Set\_x}_i} = \{X_{i, j} : j \in \mathrm{cl}_1(i)\}$ (non-empty!) and results $\{\mathtt{true}, \mathtt{false}\}$;
    - for each $k \in [n_2]$, atom $\mathit{Set\_y}_k$ with party $P_{\mathit{Set\_y}_k} = \{Y_k\}$ and results $\{\mathtt{true}, \mathtt{false}\}$.
  - *Layer 2:*
    - for each $j \in [m_1]$ and each literal $\ell \in c_j$ (on variable $x_i$), atom $\mathit{Check}_{j, \ell}$ with parties $\{X_{i, j}, C_j\}$ and single result $\{\mathtt{ok}\}$;
    - for each $t \in [m_2]$, atom $\mathit{False}_t$ with parties $\{Y_k : y_k \text{ or } \neg y_k \text{ occurs in } d_t\} \cup \{J_2\}$ and single result $\{\mathtt{false}\}$.
  - *Layer 3:* atom $\mathit{AllSat}$ with parties $\{C_1, \dots, C_{m_1}, J_1\}$ and single result $\{\mathtt{ok}\}$.
  - *Layer 4:* final atom $n_f$ with parties $P_{n_f} = \mathcal{A}$ and single result $\{\mathtt{done}\}$.

  *(To handle any variant requiring the initial atom to have a single result, prepend a 1-result initial atom $n_0'$ with $P_{n_0'} = \mathcal{A}$ and $\mathrm{next}(n_0', a, \mathtt{start}) = \{n_0\}$ for all $a \in \mathcal{A}$; this keeps the negotiation acyclic with 6 layers.)*

- **Transition map $\mathrm{next}(n, a, r)$:**
  - *From $n_0$, result $\mathtt{sat\_check}$ (Branch 1):*
    - for each $X_{i, j}$: $\mathrm{next}(n_0, X_{i, j}, \mathtt{sat\_check}) := \{\mathit{Set\_x}_i\}$;
    - for each $C_j$: $\mathrm{next}(n_0, C_j, \mathtt{sat\_check}) := \{\mathit{Check}_{j, \ell} : \ell \in c_j\} \cup \{n_f\}$;
    - for $J_1$: $\mathrm{next}(n_0, J_1, \mathtt{sat\_check}) := \{\mathit{AllSat}, n_f\}$;
    - for every $Y_k$ and $J_2$: $\mathrm{next}(n_0, a, \mathtt{sat\_check}) := \{n_f\}$.
  - *From $n_0$, result $\mathtt{unsat\_check}$ (Branch 2):*
    - for every $X_{i, j}$, $C_j$, and $J_1$: $\mathrm{next}(n_0, a, \mathtt{unsat\_check}) := \{n_f\}$;
    - for each $Y_k$: $\mathrm{next}(n_0, Y_k, \mathtt{unsat\_check}) := \{\mathit{Set\_y}_k\}$;
    - for $J_2$: $\mathrm{next}(n_0, J_2, \mathtt{unsat\_check}) := \{\mathit{False}_1, \dots, \mathit{False}_{m_2}\}$.
  - *From $\mathit{Set\_x}_i$, result $b \in \{\mathtt{true}, \mathtt{false}\}$:*
    - for each $j \in \mathrm{cl}_1(i)$ (let $\ell$ be the unique literal of $x_i$ in $c_j$):
      $$\mathrm{next}(\mathit{Set\_x}_i, X_{i, j}, b) := \begin{cases} \{\mathit{Check}_{j, \ell}, n_f\} & \text{if } x_i = b \text{ satisfies } \ell, \\ \{n_f\} & \text{otherwise.} \end{cases}$$
  - *From $\mathit{Check}_{j, \ell}$ (parties $\{X_{i, j}, C_j\}$), result $\mathtt{ok}$:*
    - $\mathrm{next}(\mathit{Check}_{j, \ell}, X_{i, j}, \mathtt{ok}) := \{n_f\}$;
    - $\mathrm{next}(\mathit{Check}_{j, \ell}, C_j, \mathtt{ok}) := \{\mathit{AllSat}, n_f\}$.
  - *From $\mathit{AllSat}$ (parties $\{C_1, \dots, C_{m_1}, J_1\}$), result $\mathtt{ok}$:*
    - for all $a \in P_{\mathit{AllSat}}$: $\mathrm{next}(\mathit{AllSat}, a, \mathtt{ok}) := \{n_f\}$.
  - *From $\mathit{Set\_y}_k$, result $b \in \{\mathtt{true}, \mathtt{false}\}$:*
    - $\mathrm{next}(\mathit{Set\_y}_k, Y_k, b) := \{\mathit{False}_t : y_k \text{ or } \neg y_k \text{ occurs in } d_t \text{ and } y_k = b \text{ does NOT satisfy } d_t\} \cup \{n_f\}$.
  - *From $\mathit{False}_t$, result $\mathtt{false}$:*
    - for all $a \in P_{\mathit{False}_t}$: $\mathrm{next}(\mathit{False}_t, a, \mathtt{false}) := \{n_f\}$.
  - *From $n_f$, result $\mathtt{done}$:*
    - for all $a \in \mathcal{A}$: $\mathrm{next}(n_f, a, \mathtt{done}) := \emptyset$.

- **Internal-state transformers:** give every agent the trivial singleton state set $Q_a = \{\bullet\}$ and set every $\delta_n(r)$ to the identity $P_n$-transformer (soundness depends purely on the control structure).

*(Well-formedness & acyclicity.)* Every atom has $P_n \neq \emptyset$ and finite $R_n \neq \emptyset$; $P_{n_0} = P_{n_f} = \mathcal{A}$; $\mathrm{next}(n, a, r) = \emptyset \iff n = n_f$ (since $m_2 \ge 1$ guarantees $\mathrm{next}(n_0, J_2, \mathtt{unsat\_check}) \neq \emptyset$ and every other non-$n_f$ transition contains $n_f$ or a Layer-1 atom); every atom lies on a directed path from $n_0$ to $n_f$ (Property (3) of `arXiv:1612.07912` `def:neg`: $n_0$ reaches every Layer-1 atom, every $\mathit{Check}_{j,\ell}$ via $C_j$, every $\mathit{False}_t$ via $J_2$, $\mathit{AllSat}$ via $J_1$, and $n_f$ via $C_j/J_1/Y_k$, while every non-$n_f$ atom has a directed edge to $n_f$ or via $\mathit{Check}_{j,\ell} \to \mathit{AllSat} \to n_f$); every $n' \in \mathrm{next}(n, a, r)$ satisfies $a \in P_{n'}$ by direct inspection; and every transition moves strictly forward across Layers $0 \to 1 \to 2 \to 3 \to 4$, so $\mathcal{N}(\varphi_1, \varphi_2)$ is acyclic and constructed in polynomial time.

---

### Step 3: Correctness ($\mathcal{N}(\varphi_1, \varphi_2)$ is sound $\iff$ $\varphi_1 \in \mathrm{SAT} \land \varphi_2 \in \mathrm{UNSAT}$)

Because the first step from $\mathbf{x}_0$ must execute $n_0$ with result either $\mathtt{sat\_check}$ (Branch 1) or $\mathtt{unsat\_check}$ (Branch 2), and no atom from Branch 2 can fire in Branch 1 (or vice versa, since $Y_k, J_2$ go directly to $\{n_f\}$ in Branch 1 and $X_{i,j}, C_j, J_1$ go directly to $\{n_f\}$ in Branch 2), the two branches are completely decoupled after $n_0$.

**1. Condition (a) (every atom enabled at some reachable marking) $\iff \varphi_1 \in \mathrm{SAT}$.**
- $n_0$ is enabled at $\mathbf{x}_0$.
- In Branch 1: every $\mathit{Set\_x}_i$ is enabled immediately after $(n_0, \mathtt{sat\_check})$. Executing all $\mathit{Set\_x}_i$ with any results puts every agent of $\mathcal{A}$ into a ready set containing $n_f$, so $n_f$ is enabled. For any $j \in [m_1]$ and literal $\ell \in c_j$ (on variable $x_i$), executing $(n_0, \mathtt{sat\_check})$ followed by $(\mathit{Set\_x}_i, b_i)$ where $b_i$ satisfies $\ell$ puts $X_{i,j}$ in $\{\mathit{Check}_{j,\ell}, n_f\}$ while $C_j$ is still in $\{\mathit{Check}_{j,\ell'} : \ell' \in c_j\} \cup \{n_f\}$, so $\mathit{Check}_{j,\ell}$ is enabled.
- In Branch 2: every $\mathit{Set\_y}_k$ is enabled immediately after $(n_0, \mathtt{unsat\_check})$. For any clause $d_t$, since $d_t$ is not a tautology, there exists an assignment $b : \{y_1, \dots, y_{n_2}\} \to \{\mathtt{true}, \mathtt{false}\}$ falsifying $d_t$; executing $(n_0, \mathtt{unsat\_check})$ followed by $(\mathit{Set\_y}_k, b(y_k))$ for all $k \in [n_2]$ puts every $Y_k$ appearing in $d_t$ into a set containing $\mathit{False}_t$ while $J_2$ still contains $\mathit{False}_t$, so $\mathit{False}_t$ is enabled.
- It remains to check $\mathit{AllSat}$ (which can only be enabled in Branch 1):
  - *($\Leftarrow$)* If $\alpha : \{x_1, \dots, x_{n_1}\} \to \{\mathtt{true}, \mathtt{false}\}$ satisfies $\varphi_1$, execute $(n_0, \mathtt{sat\_check})$, then $(\mathit{Set\_x}_i, \alpha(x_i))$ for all $i \in [n_1]$. For each clause $c_j$, pick a literal $\ell_j \in c_j$ satisfied by $\alpha$ (say on variable $x_{i_j}$); then $\mathit{Check}_{j, \ell_j}$ is enabled and firing it puts $C_j$ into $\{\mathit{AllSat}, n_f\}$. Since the parties $\{X_{i_j, j}, C_j\}$ of $\mathit{Check}_{j, \ell_j}$ are pairwise disjoint across $j = 1, \dots, m_1$, all $m_1$ atoms $\mathit{Check}_{j, \ell_j}$ fire without conflict, leaving $C_1, \dots, C_{m_1}, J_1$ all containing $\mathit{AllSat}$. Thus $\mathit{AllSat}$ is enabled.
  - *($\Rightarrow$)* Conversely, suppose $\mathit{AllSat}$ is enabled at some reachable marking $\mathbf{x}$. Then the run must have chosen $(n_0, \mathtt{sat\_check})$, and every clause agent $C_j$ ($j \in [m_1]$) must have left its post-$n_0$ ready set $\{\mathit{Check}_{j,\ell} : \ell \in c_j\} \cup \{n_f\}$ by executing some $\mathit{Check}_{j, \ell_j}$ (it cannot have executed $n_f$, which yields $\mathbf{x}_f$). For $\mathit{Check}_{j, \ell_j}$ (say $\ell_j$ is on variable $x_i$) to have fired, the unique atom $\mathit{Set\_x}_i$ must have executed with the truth value $b_i$ satisfying $\ell_j$. Because each $\mathit{Set\_x}_i$ executes at most once (by acyclicity) and synchronizes all copies $X_{i, j}$ together, the executed results of the $\mathit{Set\_x}_i$ atoms define a consistent truth assignment $\alpha$ (extending arbitrarily to any unexecuted $\mathit{Set\_x}_i$) that satisfies $\ell_j$ and hence $c_j$ for every $j \in [m_1]$. Thus $\varphi_1 \in \mathrm{SAT}$.

**2. Condition (b) (no reachable deadlock other than $\mathbf{x}_f$) $\iff \varphi_2 \in \mathrm{UNSAT}$.**
- At $\mathbf{x}_0$, $n_0$ is enabled (not a deadlock).
- *Every reachable marking in Branch 1 extends to $\mathbf{x}_f$:* Suppose $(n_0, \mathtt{sat\_check})$ has occurred and we are at any reachable marking $\mathbf{x} \neq \mathbf{x}_f$ (so $n_f$ has not yet occurred). Every atom $\mathit{Set\_x}_i$ that has not yet occurred still has all of its parties $X_{i, j}$ in ready set $\{\mathit{Set\_x}_i\}$ (since $X_{i, j}$ cannot participate in any other atom before $\mathit{Set\_x}_i$ occurs), so we may execute all remaining $\mathit{Set\_x}_i$ atoms with arbitrary results. Now every agent $a \in \mathcal{A}$ has $n_f \in \mathbf{x}'(a)$ (because every post-$\mathit{Set\_x}_i$, post-$\mathit{Check}_{j,\ell}$, and post-$\mathit{AllSat}$ ready set, as well as the post-$n_0$ ready sets of $C_j, J_1, Y_k, J_2$, contains $n_f$). Executing $(n_f, \mathtt{done})$ reaches $\mathbf{x}_f$. Thus Branch 1 is completely deadlock-free regardless of $\varphi_1$.
- *Branch 2 has no reachable deadlock $\iff \varphi_2 \in \mathrm{UNSAT}$:*
  - *($\Leftarrow$)* Suppose $\varphi_2 \in \mathrm{UNSAT}$, and consider any reachable marking $\mathbf{x} \neq \mathbf{x}_f$ after $(n_0, \mathtt{unsat\_check})$. Execute every remaining unexecuted $\mathit{Set\_y}_k$ (each has single party $Y_k$ still at $\{\mathit{Set\_y}_k\}$) with arbitrary results, producing a marking $\mathbf{x}'$ in which every $Y_k$ contains $n_f$, and all $X_{i,j}, C_j, J_1$ contain $n_f$. If some $\mathit{False}_t$ already occurred earlier, then $J_2$ is at $\{n_f\}$, so every agent in $\mathcal{A}$ contains $n_f$ and executing $(n_f, \mathtt{done})$ reaches $\mathbf{x}_f$. Otherwise, $J_2$ is still at $\{\mathit{False}_1, \dots, \mathit{False}_{m_2}\}$, and the executed results of $\mathit{Set\_y}_1, \dots, \mathit{Set\_y}_{n_2}$ define a total assignment $\beta$ to $y_1, \dots, y_{n_2}$. Since $\varphi_2$ is unsatisfiable, some clause $d_t$ is falsified by $\beta$, meaning every $Y_k$ occurring in $d_t$ has $\mathit{False}_t \in \mathbf{x}'(Y_k)$. Hence $\mathit{False}_t$ is enabled; executing it sends $J_2$ (and its parties) to $\{n_f\}$, after which $n_f$ is enabled and reaches $\mathbf{x}_f$.
  - *($\Rightarrow$)* Conversely, suppose $\varphi_2 \in \mathrm{SAT}$ with satisfying assignment $\beta$. Execute $(n_0, \mathtt{unsat\_check})$, followed by $(\mathit{Set\_y}_k, \beta(y_k))$ for all $k \in [n_2]$. At the resulting marking $\mathbf{x}$: no $\mathit{Set\_y}_k$ or $\mathit{Set\_x}_i$ or $\mathit{Check}_{j,\ell}$ or $\mathit{AllSat}$ or $n_0$ is available; for every clause $d_t$, since $\beta$ satisfies some literal of $d_t$ on some variable $y_k$, we have $\mathit{False}_t \notin \mathbf{x}(Y_k)$, so no $\mathit{False}_t$ is enabled; and $n_f \notin \mathbf{x}(J_2)$, so $n_f$ is not enabled. Since $\mathbf{x} \neq \mathbf{x}_f$, $\mathbf{x}$ is a deadlock, violating Condition (b).

Combining (1) and (2): $\mathcal{N}(\varphi_1, \varphi_2)$ is sound iff $\varphi_1 \in \mathrm{SAT}$ and $\varphi_2 \in \mathrm{UNSAT}$. Together with $\mathrm{DP}$ membership, this establishes $\mathrm{DP}$-completeness. $\square$

---

## Verification

See [verify.py](verify.py) (zero-float exact stdlib verification, AST-checked):
- **Suite 1:** Concrete 4-way check of `(SAT, UNSAT) → SOUND`, `(SAT, SAT) → UNSOUND` (deadlock in Branch 2, `AllSat` enabled), `(UNSAT, UNSAT) → UNSOUND` (`AllSat` unreachable, zero deadlocks), and `(UNSAT, SAT) → UNSOUND` (both fail), plus exact verification of all syntactic negotiation axioms (acyclicity, non-empty parties/results, agent membership in `next`, $P_{n_0} = P_{n_f} = \mathcal{A}$).
- **Suite 2:** 60 randomized `SAT-UNSAT` CNF pairs (1–2 variables, 0–4 clauses, including tautologies, duplicate literals, empty clauses, empty formulas) plus an explicit 3-variable check, exhaustively exploring the entire reachability graph of $\mathcal{N}(\varphi_1, \varphi_2)$ and asserting `is_sound == (is_sat(phi1) and not is_sat(phi2))` with `0` mismatches.
- **Suite 3:** 1-result initial atom wrapper verification (`n_0' -> n_0`) and exact polynomial size bounds.
- **Suite 4:** Zero-float/complex AST audit (`AST_BAD: []`).

## References

1. J. Desel, J. Esparza, and P. Hoffmann, *On Negotiation as Concurrency Primitive*, in *Proc. CONCUR 2013*, *LNCS* **8052**, pp. 440–454, Springer, 2013 (`doi:10.1007/978-3-642-40184-8_31`, `arXiv:1307.2145`).
2. J. Desel, J. Esparza, and P. Hoffmann, *Negotiation as concurrency primitive*, *Acta Informatica* **56**(2), pp. 93–159, 2019 (online 2018; `doi:10.1007/s00236-018-0318-9`, `arXiv:1612.07912`).
3. J. Esparza, D. Kuperberg, A. Muscholl, and I. Walukiewicz, *Soundness in Negotiations*, in *Proc. CONCUR 2016*, *LIPIcs* **59**, pp. 12:1–12:13, 2016 (`doi:10.4230/LIPIcs.CONCUR.2016.12`, `arXiv:1703.05137`).
4. C. H. Papadimitriou and M. Yannakakis, *The complexity of facets (and some facets of complexity)*, in *Proc. STOC 1982*, pp. 255–260, 1982.
