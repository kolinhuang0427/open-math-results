# $\mathrm{coNP}$-Completeness of `DOMINATING OUTCOME` and `EXISTENCE OF DOMINATING OUTCOME` for Consistent GCP-Nets and CP-Nets

This note proves the conjecture stated at the end of Section 7 (p. 430) of Goldsmith, Lang, Truszczyński, and Wilson (*JAIR* **33**, 2008, pp. 403–432): both `DOMINATING OUTCOME` and `EXISTENCE OF DOMINATING OUTCOME`, restricted to consistent GCP-nets, are **$\mathrm{coNP}$-complete**. We establish two stronger hardness theorems: one for globally consistent propositional *CP-nets* (locally consistent and locally complete), and one for globally consistent monotone conjunctive-form *GCP-nets* with at most $3$ parents per variable.

## 1. Preliminaries

Following Goldsmith et al. (2008) (journal pagination; PDF page = journal page $- 402$):

- **GCP-nets (Definition 1, p. 406):** Over a finite set of binary variables $V$, a *GCP-net* $C$ is a set of conditional preference rules $p : l > \neg l$, where $l$ is a literal on some variable $x \in V$ and $p$ is a propositional formula over $V \setminus \{x\}$. Define $p_C^+(x)$ (resp. $p_C^-(x)$) as the disjunction of all $p$ with a rule $p : x > \neg x$ (resp. $p : \neg x > x$) in $C$ (with the empty disjunction equal to $\bot$). The *size* of $C$ is the total size of the formulas $p_C^+(x), p_C^-(x)$ over $x \in V$ (§2, p. 408). A GCP-net is in *conjunctive form* if every rule condition $p$ is a (possibly empty) conjunction of literals. The *parents* of $x$ are the variables occurring in $p_C^+(x)$ or $p_C^-(x)$.
- **Improving flips, dominance, and consistency (Definition 2, p. 406):** An *outcome* is a truth assignment $\gamma : V \to \{0, 1\}$ (identifying $1$ with $v$ and $0$ with $\neg v$). There is an *improving flip* from $\alpha$ to $\beta$ on variable $x$ if $\alpha$ and $\beta$ agree on $V \setminus \{x\}$, either ($\alpha(x) = 0, \beta(x) = 1$, and $\alpha \models p_C^+(x)$) or ($\alpha(x) = 1, \beta(x) = 0$, and $\alpha \models p_C^-(x)$). (Note: since $x$ does not appear in $p_C^\pm(x)$, $\alpha \models p_C^\pm(x) \iff \beta \models p_C^\pm(x)$.) Write $\alpha \prec_C \beta$ if there is a non-empty sequence of improving flips from $\alpha$ to $\beta$. $C$ is *consistent* if there is no outcome $\alpha$ with $\alpha \prec_C \alpha$ (equivalently, the directed flip graph on $\{0, 1\}^V$ is acyclic).
- **CP-nets (Definitions 4–5, p. 407):** A GCP-net $C$ is *locally consistent* if $p_C^+(x) \land p_C^-(x)$ is unsatisfiable for every $x \in V$, and *locally complete* if $p_C^+(x) \lor p_C^-(x)$ is a tautology for every $x \in V$. A *propositional CP-net* is a locally consistent and locally complete GCP-net.
- **Optimality in consistent GCP-nets (Definition 9, p. 424; Lemma 9, p. 425):** In a consistent GCP-net $C$, an outcome $\alpha$ is *non-dominated* iff it has no outgoing improving flip (out-degree $0$ in the flip graph), and *dominating* (equivalently, *strongly dominating*) iff it is the **unique** non-dominated outcome of $C$ (Lemma 9(4)).
- **Decision problems and membership (Proposition 13, pp. 429–430):**
  - `DOMINATING OUTCOME` (for consistent GCP-nets): given a consistent GCP-net $C$ and an outcome $\alpha$, decide whether $\alpha$ is dominating in $C$.
  - `EXISTENCE OF DOMINATING OUTCOME` (for consistent GCP-nets): given a consistent GCP-net $C$, decide whether $C$ has a dominating outcome.
  - Both problems belong to $\mathrm{coNP}$ by Proposition 13 (pp. 429–430).

By the promise-problem convention of Section 3.1 (p. 410), a reduction from `UNSAT` only needs to construct networks that are guaranteed to be consistent for every input formula $\phi$ (both satisfiable and unsatisfiable).

---

## 2. Theorem 1: $\mathrm{coNP}$-Completeness for Consistent Propositional CP-Nets

**Theorem 1.** *The problems `DOMINATING OUTCOME` and `EXISTENCE OF DOMINATING OUTCOME`, restricted to consistent propositional CP-nets (and hence also restricted to consistent GCP-nets), are $\mathrm{coNP}$-complete.*

*Proof.* Membership in $\mathrm{coNP}$ holds by Proposition 13 (p. 429). We give a polynomial-time many-one reduction from `UNSAT` (given a propositional formula $\phi$ over variables $x_1, \dots, x_n$, $n \ge 0$, decide whether $\phi$ has no satisfying assignment).

Introduce a fresh variable $x_0$, duplicate variables $x'_0, x'_1, \dots, x'_n$, and a control variable $y$. Let
$$V = \{x_0, x_1, \dots, x_n,\ x'_0, x'_1, \dots, x'_n,\ y\} \qquad (|V| = 2n + 3).$$
Write $x = (x_0, \dots, x_n)$ and $x' = (x'_0, \dots, x'_n)$, and define the propositional formulas over $V \setminus \{y\}$:
$$\psi(x) := \neg x_0 \land \phi(x_1, \dots, x_n), \qquad \mathsf{Eq}(x, x') := \bigwedge_{i=0}^n \bigl((x_i \land x'_i) \lor (\neg x_i \land \neg x'_i)\bigr).$$
Define the GCP-net $C_{\mathrm{CP}}(\phi)$ over $V$ by the rules $p^+(v) : v > \neg v$ and $p^-(v) : \neg v > v$, where:
- for each $i \in \{0, \dots, n\}$:
  $$p^+(x_i) = y \lor x'_i, \qquad p^-(x_i) = \neg y \land \neg x'_i,$$
  $$p^+(x'_i) = y \lor x_i, \qquad p^-(x'_i) = \neg y \land \neg x_i;$$
- for $y$:
  $$p^+(y) = \neg\psi(x) \lor \neg\mathsf{Eq}(x, x'), \qquad p^-(y) = \psi(x) \land \mathsf{Eq}(x, x').$$
(If negation normal form is preferred, apply De Morgan's laws to $\neg\psi(x)$ and $\neg\mathsf{Eq}(x, x')$ in linear time.) Also define the target outcome $\alpha^* = (1^{n+1}, 1^{n+1}, 1)$, which sets every variable in $V$ to $1$. Clearly $C_{\mathrm{CP}}(\phi)$ and $\alpha^*$ are computable in polynomial time (total formula size $O(n + |\phi|)$).

We verify four claims:

1. **Valid propositional CP-net.** No variable appears in its own preference conditions ($p^\pm(x_i)$ uses only $\{y, x'_i\}$; $p^\pm(x'_i)$ uses only $\{y, x_i\}$; $p^\pm(y)$ uses only $\{x_0, \dots, x_n, x'_0, \dots, x'_n\}$). For every $v \in V$, De Morgan's laws give $p^-(v) \equiv \neg p^+(v)$, so $p^+(v) \land p^-(v)$ is unsatisfiable and $p^+(v) \lor p^-(v)$ is a tautology. Thus $C_{\mathrm{CP}}(\phi)$ is locally consistent and locally complete, hence a propositional CP-net (Definition 5). *(If $\phi$ is a constant $\top$ or $\bot$ with $n = 0$, the same formulas work unchanged: $V = \{x_0, x'_0, y\}$.)*

2. **Global consistency.** Partition $\{0, 1\}^V$ into four pairwise disjoint sets:
   $$\begin{aligned}
   S_0 &= \{(x, x', 0) : x \neq x'\}, & S_1 &= \{(x, x, 0) : \psi(x) = 0\}, \\
   S_2 &= \{(x, x', 1)\}, & S_3 &= \{(x, x, 0) : \psi(x) = 1\}.
   \end{aligned}$$
   Let $d_H(x, x') = |\{i \in \{0, \dots, n\} : x_i \neq x'_i\}|$ denote Hamming distance and $|x| = \sum_{i=0}^n x_i$. Define the integer potential $\Phi : \{0, 1\}^V \to \{0, \dots, 3n + 5\}$ by
   $$\Phi(x, x', y) = \begin{cases}
   (n + 1) - d_H(x, x') & \text{if } (x, x', y) \in S_0, \\
   n + 1 & \text{if } (x, x', y) \in S_1, \\
   (n + 2) + |x| + |x'| & \text{if } (x, x', y) \in S_2, \\
   3n + 5 & \text{if } (x, x', y) \in S_3.
   \end{cases}$$
   Notice that $\Phi(S_0) \subseteq \{0, \dots, n\}$, $\Phi(S_1) = \{n + 1\}$, $\Phi(S_2) \subseteq \{n + 2, \dots, 3n + 4\}$, and $\Phi(S_3) = \{3n + 5\}$. We check every improving flip $\gamma \to \gamma'$:
   - **$\gamma = (x, x', 0) \in S_0$ ($\Phi(\gamma) \le n$):**
     - Flipping $x_i$: since $y = 0$, $p^+(x_i) = x'_i$ and $p^-(x_i) = \neg x'_i$, so an improving flip changes $x_i$ from $\neg x'_i$ to $x'_i$, reducing $d_H(x, x')$ by $1$. If the new distance is $\ge 1$, then $\gamma' \in S_0$ and $\Phi(\gamma') = \Phi(\gamma) + 1 > \Phi(\gamma)$; if it drops to $0$, then $\gamma' \in S_1 \cup S_3$ and $\Phi(\gamma') \ge n + 1 > \Phi(\gamma)$.
     - Flipping $x'_i$: symmetric to flipping $x_i$.
     - Flipping $y$: $y$ changes from $0$ to $1$, so $\gamma' \in S_2$ and $\Phi(\gamma') \ge n + 2 > \Phi(\gamma)$.
   - **$\gamma = (x, x, 0) \in S_1$ ($\Phi(\gamma) = n + 1$):**
     - No $x_i$ or $x'_i$ can flip: since $y = 0$ and $x_i = x'_i$, if $x_i = 0$ then $p^+(x_i) = x'_i = 0$, and if $x_i = 1$ then $p^-(x_i) = \neg x'_i = 0$ (and symmetrically for $x'_i$).
     - Flipping $y$: since $\psi(x) = 0$, $p^+(y) = 1$, so $y$ flips from $0$ to $1$, giving $\gamma' \in S_2$ with $\Phi(\gamma') \ge n + 2 > n + 1 = \Phi(\gamma)$.
   - **$\gamma = (x, x', 1) \in S_2$ ($\Phi(\gamma) \le 3n + 4$):**
     - Flipping $x_i$ or $x'_i$: since $y = 1$, $p^+(x_i) = p^+(x'_i) = 1$ and $p^-(x_i) = p^-(x'_i) = 0$, so only $0 \to 1$ flips are improving. Thus $\gamma' \in S_2$ and $\Phi(\gamma') = \Phi(\gamma) + 1 > \Phi(\gamma)$.
     - Flipping $y$: $p^-(y) = \psi(x) \land \mathsf{Eq}(x, x')$, so $y$ flips from $1$ to $0$ only when $x = x'$ and $\psi(x) = 1$, giving $\gamma' \in S_3$ with $\Phi(\gamma') = 3n + 5 > 3n + 4 \ge \Phi(\gamma)$.
   - **$\gamma = (x, x, 0) \in S_3$:** No $x_i$ or $x'_i$ can flip (since $y = 0$ and $x_i = x'_i$), and $y$ cannot flip (since $\psi(x) = 1$ and $\mathsf{Eq}(x, x') = 1$ give $p^+(y) = 0$). Thus $S_3$ has zero outgoing flips.

   Because $\Phi(\gamma') > \Phi(\gamma)$ on every improving flip, no outcome satisfies $\gamma \prec_{C_{\mathrm{CP}}(\phi)} \gamma$. Hence $C_{\mathrm{CP}}(\phi)$ is globally consistent for every formula $\phi$.

3. **Exact set of non-dominated outcomes.** By the case analysis above:
   - Every $\gamma \in S_0$ has an improving flip on $y$ (since $x \neq x' \implies \neg\mathsf{Eq}(x, x') = 1 \implies p^+(y) = 1$).
   - Every $\gamma \in S_1$ has an improving flip on $y$ (since $\psi(x) = 0 \implies p^+(y) = 1$).
   - Every $\gamma = (x, x', 1) \in S_2 \setminus \{\alpha^*\}$ has at least one variable $v \in \{x_0, \dots, x_n, x'_0, \dots, x'_n\}$ assigned $0$, which has an improving flip $0 \to 1$ (since $y = 1$).
   - $\alpha^* = (1^{n+1}, 1^{n+1}, 1)$ has no outgoing flips: every $x_i, x'_i$ is $1$ with $p^- = 0$, and $y = 1$ with $x_0 = 1 \implies \psi(1^{n+1}) = 0 \implies p^-(y) = 0$.
   - Every $\gamma \in S_3$ has no outgoing flips.

   Therefore, the exact set of non-dominated outcomes of $C_{\mathrm{CP}}(\phi)$ is
   $$\mathrm{ND}\bigl(C_{\mathrm{CP}}(\phi)\bigr) = \{\alpha^*\} \cup \bigl\{((0, \tau), (0, \tau), 0) : \tau \in \{0, 1\}^n,\ \tau \models \phi\bigr\}.$$
   Since $\alpha^*$ has $y = 1$ while every element of $S_3$ has $y = 0$, these sets are disjoint, so $|\mathrm{ND}(C_{\mathrm{CP}}(\phi))| = 1 + |M(\phi)|$ (where $M(\phi)$ is the set of satisfying assignments of $\phi$).

4. **Correctness of both reductions.** By Lemma 9(4) (p. 425), since $C_{\mathrm{CP}}(\phi)$ is consistent:
   - $\alpha^*$ is dominating in $C_{\mathrm{CP}}(\phi)$ $\iff$ $\mathrm{ND}(C_{\mathrm{CP}}(\phi)) = \{\alpha^*\}$ $\iff$ $|M(\phi)| = 0$ $\iff$ $\phi \in \mathrm{UNSAT}$;
   - $C_{\mathrm{CP}}(\phi)$ has a dominating outcome $\iff$ $|\mathrm{ND}(C_{\mathrm{CP}}(\phi))| = 1$ $\iff$ $|M(\phi)| = 0$ $\iff$ $\phi \in \mathrm{UNSAT}$.

*(Note: the dummy variable $x_0$ is essential so that when $\phi$ has $1^n$ as its unique satisfying assignment, $(1^{n+1}, 1^{n+1}, 1)$ remains non-dominated and distinct from $((0, 1^n), (0, 1^n), 0)$.)*

Thus both problems are $\mathrm{coNP}$-complete for consistent propositional CP-nets, and hence also for consistent GCP-nets. $\square$

---

## 3. Theorem 2: Conjunctive-Form Monotone Bounded-Parent Consistent GCP-Nets

**Theorem 2.** *The problems `DOMINATING OUTCOME` and `EXISTENCE OF DOMINATING OUTCOME` remain $\mathrm{coNP}$-complete when restricted to consistent GCP-nets that are in conjunctive form, monotone ($p^-(v) \equiv \bot$ for all $v \in V$), have rule conditions of at most $2$ literals, and have at most $3$ parents per variable (so even explicit preference tables have size at most $2^3 = 8$ per variable).*

*Proof.* Membership in $\mathrm{coNP}$ holds by Proposition 13. We reduce from `3-UNSAT`: given a 3-CNF formula $\phi = K_1 \land \dots \land K_m$ over variables $x_1, \dots, x_n$ ($n \ge 1$, $m \ge 1$, each clause $K_j = (\ell_{j,1} \lor \ell_{j,2} \lor \ell_{j,3})$ a disjunction of $3$ literals, padded by repeating a literal if shorter; an empty clause yields a trivial **YES**-instance of `3-UNSAT`, which we map to the padded unsatisfiable 3-CNF $(x_1 \lor x_1 \lor x_1) \land (\neg x_1 \lor \neg x_1 \lor \neg x_1)$ yielding a YES-instance of both dominating-outcome problems, while an empty formula $m = 0$ is a trivial **NO**-instance of `3-UNSAT`, which we map to the padded tautology $(x_1 \lor \neg x_1 \lor x_1)$ yielding a NO-instance), construct $C_{\mathrm{conj}}(\phi)$ over
$$V = \{x_0, x_1, \dots, x_n,\ a_1, \dots, a_m,\ c_1, \dots, c_m,\ g_1, \dots, g_m,\ y\} \qquad (|V| = n + 3m + 2).$$
Write $g_0 := x_0$ as shorthand. Include **no** negative rules (so $p^-(v) = \bot$ for all $v \in V$), and include the following positive rules (dropping any contradictory condition $\neg\ell_{j,1} \land \neg\ell_{j,2}$ if $\ell_{j,1} = \neg\ell_{j,2}$):
- for each $i \in \{0, \dots, n\}$: $y : x_i > \neg x_i$ (parents: $\{y\}$, count $1$);
- for each $j \in \{1, \dots, m\}$:
  - $y : a_j > \neg a_j$ and $(\neg\ell_{j,1} \land \neg\ell_{j,2}) : a_j > \neg a_j$ (parents $\subseteq \{y, \mathrm{var}(\ell_{j,1}), \mathrm{var}(\ell_{j,2})\}$, count $\le 3$);
  - $y : c_j > \neg c_j$ and $(a_j \land \neg\ell_{j,3}) : c_j > \neg c_j$ (parents $\subseteq \{y, a_j, \mathrm{var}(\ell_{j,3})\}$, count $\le 3$);
  - $g_{j-1} : g_j > \neg g_j$ and $c_j : g_j > \neg g_j$ (parents: $\{g_{j-1}, c_j\}$, count $2$);
- for $y$: $g_m : y > \neg y$ (parents: $\{g_m\}$, count $1$).

Let $\alpha^* = \mathbf{1}^{|V|}$ be the all-$1$ outcome. The construction runs in polynomial time, every rule condition is a conjunction of $1$ or $2$ literals, no variable occurs in its own rule conditions, and every variable has at most $3$ parents.

1. **Global consistency.** Because $p^-(v) = \bot$ for every $v \in V$, every improving flip changes one variable from $0$ to $1$, strictly increasing the Hamming weight $\sum_{v \in V} \gamma(v)$. Hence $C_{\mathrm{conj}}(\phi)$ is acyclic (globally consistent) for every 3-CNF $\phi$.

2. **Exact characterization of non-dominated outcomes.** An outcome $\gamma$ is non-dominated iff for every $v \in V$, $\gamma(v) = 0 \implies \gamma \not\models p^+(v)$.
   - **Case $\gamma(y) = 1$:** Every $x_i$ ($0 \le i \le n$), $a_j$, and $c_j$ has $y$ as a disjunct of $p^+$, forcing $\gamma(x_i) = \gamma(a_j) = \gamma(c_j) = 1$ for all $i, j$. Since $g_0 = x_0 = 1$ and $p^+(g_j) = g_{j-1} \lor c_j$, induction on $j = 1, \dots, m$ forces $\gamma(g_j) = 1$ for all $j$. Conversely, $\alpha^* = \mathbf{1}^{|V|}$ has no $0$-coordinates and $p^- \equiv \bot$, so $\alpha^*$ is the **unique** non-dominated outcome with $\gamma(y) = 1$.
   - **Case $\gamma(y) = 0$:** Since $p^+(y) = g_m$, non-domination forces $\gamma(g_m) = 0$. Since $p^+(g_j) = g_{j-1} \lor c_j$, downward induction from $j = m$ to $1$ forces $\gamma(c_j) = 0$ and $\gamma(g_{j-1}) = 0$ for all $j$; in particular, $\gamma(x_0) = \gamma(g_0) = 0$.
     - If $\gamma$ is non-dominated, let $\tau = (\gamma(x_1), \dots, \gamma(x_n))$. For each $j \in \{1, \dots, m\}$, non-domination of $a_j$ forces $\gamma(a_j) = 1$ whenever $\tau \models \neg\ell_{j,1} \land \neg\ell_{j,2}$, while non-domination of $c_j = 0$ forces $\neg(\gamma(a_j) = 1 \land \tau \models \neg\ell_{j,3})$. Thus $\tau$ cannot simultaneously satisfy $\neg\ell_{j,1}, \neg\ell_{j,2}, \neg\ell_{j,3}$, so $\tau \models K_j$ for every $j$, i.e., $\tau \models \phi$.
     - Conversely, if $\tau \in \{0, 1\}^n$ satisfies $\phi$, define $\gamma_\tau$ by setting $\gamma_\tau(x_0) = 0$, $(\gamma_\tau(x_1), \dots, \gamma_\tau(x_n)) = \tau$, $\gamma_\tau(a_j) = \mathbf{1}[\tau \models \neg\ell_{j,1} \land \neg\ell_{j,2}]$, $\gamma_\tau(c_j) = 0$, $\gamma_\tau(g_j) = 0$, and $\gamma_\tau(y) = 0$. Then: no $x_i$ flips ($\gamma_\tau(y) = 0$); no $a_j = 0$ flips ($\gamma_\tau(y) = 0$ and $\tau \not\models \neg\ell_{j,1} \land \neg\ell_{j,2}$); no $c_j = 0$ flips ($\gamma_\tau(y) = 0$, and since $\tau \models K_j$, $\gamma_\tau(a_j)$ and $\neg\ell_{j,3}(\tau)$ cannot both be $1$); no $g_j = 0$ flips ($\gamma_\tau(g_{j-1}) = \gamma_\tau(c_j) = 0$); and $y = 0$ does not flip ($\gamma_\tau(g_m) = 0$). Hence $\gamma_\tau$ is non-dominated and distinct from $\alpha^*$ (since $\gamma_\tau(y) = 0 \neq 1$).

   Therefore, $C_{\mathrm{conj}}(\phi)$ has a non-dominated outcome other than $\alpha^*$ if and only if $\phi \in \mathrm{SAT}$. (In fact, the exact number of non-dominated outcomes is $1 + \sum_{\tau \models \phi} 2^{|\{j \in [m] : \tau \models (\ell_{j,1} \lor \ell_{j,2}) \land \ell_{j,3}\}|}$.) By Lemma 9(4):
   - $\alpha^*$ is dominating in $C_{\mathrm{conj}}(\phi)$ $\iff$ $\phi \in \mathrm{UNSAT}$;
   - $C_{\mathrm{conj}}(\phi)$ has a dominating outcome $\iff$ $\phi \in \mathrm{UNSAT}$.

This completes the proof of Theorem 2 and resolves the conjecture of Goldsmith et al. (2008, p. 430). $\square$

---

## 4. References

- J. Goldsmith, J. Lang, M. Truszczyński, and N. Wilson, *The Computational Complexity of Dominance and Consistency in CP-Nets*, *J. Artif. Intell. Res.* **33** (2008), 403–432 (`doi:10.1613/jair.2627`).
