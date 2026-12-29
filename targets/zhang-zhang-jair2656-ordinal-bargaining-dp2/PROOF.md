# Proof: Exact $\mathbf{DP_2}$-Completeness of Zhang–Zhang Ordinal Bargaining Solution Checking

- **Target problem:** Dongmo Zhang & Yan Zhang, *An Ordinal Bargaining Solution with Fixed-Point Property*, *Journal of Artificial Intelligence Research* **33** (2008), pp. 433–464 (`doi:10.1613/jair.2656`, `jair:10578/25311`, `arXiv:1405.5201`, `Zbl 1165.91390`), §9 Conclusion, p. 461 (PDF p. 29), closing the gap between Theorem 10 ($\mathrm{DP}$-hard, p. 459) and Theorem 9 ($\Delta_3^p = \mathrm{P}^{\Sigma_2^p}$, p. 458).
- **Status:** Complete self-contained proof (non-peer-reviewed; not formalized in Lean 4). Computational sanity checks are implemented in pure integer arithmetic in `verify.py`.

---

## 1. Exact Model Scope and Definitions

We follow the exact finite, **non-closed** propositional model of §7 (pp. 455–459; see also *"where $X_1$ and $X_2$ are finite"* on p. 455, *"This is why we do not assume logical closedness in general"* on p. 451, and syntactic syntax-dependence in Example 6, p. 446). Note that Zhang & Zhang also consider logically closed demand sets in axiomatic sections (§4.2/§5.3); Theorems 9–10 and §9 explicitly measure formula count $|X_1| + |X_2|$ over finite input sets.

- **Definition 1 (p. 437) & §2.3 (pp. 439–440):** A bargaining game is a pair $G = ((X_1, \succcurlyeq_1), (X_2, \succcurlyeq_2))$, where each $X_i$ is a finite logically consistent set of propositional formulas and $\succcurlyeq_i$ is a total preorder on $X_i$ satisfying the logical constraint:
  $$\text{(LC)}\qquad \phi_1, \dots, \phi_n \vdash \psi \implies \exists k \in \{1,\dots,n\},\; \psi \succcurlyeq_i \phi_k$$
  for all $\phi_1, \dots, \phi_n, \psi \in X_i$. Equivalently, $\succcurlyeq_i$ induces a hierarchy $X_i = X_i^1 \cup \dots \cup X_i^{m_i}$ ($X_i^j \cap X_i^k = \emptyset$ for $j \ne k$, with $\phi \succ_i \psi \iff j < k$, so $X_i^1$ is most entrenched). Write $X_i^{\le k} = \bigcup_{j=1}^k X_i^j$ (with $X_i^j = \emptyset$ for $j > m_i$, and $X_i^{\le 0} = \emptyset$).
- **Definition 2 (p. 441):** A pair $(D_1, D_2)$ is a *deal* of $G$, written $(D_1, D_2) \in \Omega(G)$, iff for each $i \in \{1, 2\}$ (writing $-i = 3 - i$):
  1. $D_i \subseteq X_i$;
  2. $X_1 \cap X_2 \subseteq D_i$ (syntactic intersection);
  3. for each $k = 1, 2, \dots$, $D_i \cap X_i^k$ is a maximal subset of $X_i^k$ such that $(D_i \cap X_i^{\le k}) \cup D_{-i}$ is consistent.
- **Lemma 2 (p. 443) & Definition 3 (p. 443):** Let $M = \max(m_1, m_2)$ and $C_k = X_1^{\le k} \cup X_2^{\le k} \cup (X_1 \cap X_2)$ for $k \in \{0, \dots, M\}$. Then
  $$\pi_{\max}^G = \max\{k \in \{0, \dots, M\} : C_k \text{ is consistent}\},$$
  the *core* is $(\Phi_1, \Phi_2) = (X_1^{\le \pi_{\max}^G}, X_2^{\le \pi_{\max}^G})$, the set of core-extending deals is $\gamma(G) = \{(D_1, D_2) \in \Omega(G) : \Phi_1 \subseteq D_1,\; \Phi_2 \subseteq D_2\}$, and the bargaining solution is
  $$F(G) = \Bigl(\bigcap_{(D_1,D_2)\in\gamma(G)} D_1,\;\; \bigcap_{(D_1,D_2)\in\gamma(G)} D_2\Bigr).$$

*(Minor VoR cross-reference typos noted for readers comparing against pp. 456–458: the proof of Theorem 9 cites "Theorem 8" for core checking [actually Theorem 7] and "Thorem 7" for deal checking [actually Theorem 6]; the proof of Theorem 7 omits $X_1 \cap X_2$ when checking core consistency; the proof of Theorem 6 writes $X_1^k$ instead of $X_1^j$ in one displayed union. Our proofs below use the exact formulas of Definition 2 and Lemma 2.)*

**Lemma 0 (Boundary validity and non-emptiness).** For every finite consistent pair $(X_1, X_2)$ (even without `(LC)`), $\pi_{\max}^G \in \{0, \dots, M\}$ is well-defined and $\gamma(G) \ne \emptyset$.

*Proof.* At $k = 0$, $C_0 = X_1 \cap X_2 \subseteq X_1$ is consistent because $X_1$ is consistent. Since $C_0 \subseteq C_1 \subseteq \dots \subseteq C_M = X_1 \cup X_2$, the maximum consistent index $\pi_{\max}^G \in \{0, \dots, M\}$ exists uniquely (giving $\pi_{\max}^G = M$ and $\Phi_i = X_i$ when $X_1 \cup X_2$ is consistent, and $\pi_{\max}^G = 0$ when $m_1 = m_2 = 0$ or $C_1$ is inconsistent). Starting from $D_1 = \Phi_1 \cup (X_1 \cap X_2)$ and $D_2 = \Phi_2 \cup (X_1 \cap X_2)$ (consistent since $D_1 \cup D_2 = C_{\pi_{\max}^G}$), greedily extend $D_1$ level-by-level for $k = \pi_{\max}^G + 1, \dots, m_1$ to a maximal subset consistent with $D_1 \cup D_2$, and then greedily extend $D_2$ level-by-level for $k = \pi_{\max}^G + 1, \dots, m_2$ to a maximal subset consistent with $D_1 \cup D_2$. Condition (3) holds for player 2 directly, and for player 1 every $\psi \in X_1^k \setminus D_1$ was already inconsistent with $D_1^{\le k} \cup \Phi_2 \cup (X_1 \cap X_2) \subseteq D_1^{\le k} \cup D_2$, hence remains inconsistent after extending $D_2$. Thus $(D_1, D_2) \in \gamma(G)$. $\square$

---

## 2. Main Theorems

Recall the second level of the Boolean hierarchy over $\Sigma_2^p$:
$$\mathbf{DP_2} = \mathrm{BH}_2(\Sigma_2^p) = \{L_1 \cap L_2 : L_1 \in \Sigma_2^p,\; L_2 \in \Pi_2^p\}.$$
Notice $\Sigma_2^p \cup \Pi_2^p \subseteq \mathbf{DP_2} \subseteq \Theta_3^p = \mathrm{P}^{\Sigma_2^p}[\log n] \subseteq \Delta_3^p = \mathrm{P}^{\Sigma_2^p}$.

- **Theorem A (Exact complexity of solution checking — Theorems 9–10 / §9, p. 461).** Given a finite bargaining game $G = ((X_1, \succcurlyeq_1), (X_2, \succcurlyeq_2))$ satisfying `(LC)` and a candidate profile $(S_1, S_2)$ of finite sets of propositional formulas, deciding whether $(S_1, S_2) = F(G)$ is **$\mathbf{DP_2}$-complete**.
- **Theorem B (Single-formula membership).** Given $G$, $i \in \{1, 2\}$, and a formula $\phi$, deciding whether $\phi \in F_i(G)$ is **$\Pi_2^p$-complete**.

---

## 3. Proof of Upper Bounds ($\mathbf{DP_2}$ and $\Pi_2^p$)

For an instance $(G, (S_1, S_2))$, let $M = \max(m_1, m_2)$ and $C_k = X_1^{\le k} \cup X_2^{\le k} \cup (X_1 \cap X_2)$.

1. **$\mathrm{core}(k)$ is in $\mathrm{DP}$.** For $k \in \{0, \dots, M\}$, define
   $$\mathrm{core}(k) \;\equiv\; (\exists \tau_0:\, \tau_0 \models C_k) \;\land\; (\forall \tau_1:\, [k = M \lor \tau_1 \not\models C_{k+1}]).$$
   By monotonicity $C_0 \subseteq C_1 \subseteq \dots \subseteq C_M$ and Lemma 0, $\mathrm{core}(k)$ holds for the unique index $k = \pi_{\max}^G$ (including $k = 0$ and $k = M$).

2. **$\mathrm{deal}(D_1, D_2)$ is in $\mathrm{DP}$.** Given $(D_1, D_2)$, check in polynomial time that $D_i \subseteq X_i$ and $X_1 \cap X_2 \subseteq D_i$ for $i \in \{1, 2\}$. For each $\psi \in X_i$, let $k_i(\psi) \in \{1, \dots, m_i\}$ be the unique level index with $\psi \in X_i^{k_i(\psi)}$. Then $(D_1, D_2) \in \Omega(G)$ iff
   $$(\exists \sigma:\, \sigma \models D_1 \cup D_2) \;\land\; \bigl(\forall i \in \{1,2\},\; \forall \psi \in X_i \setminus D_i,\; \forall \tau:\; \tau \not\models (D_i \cap X_i^{\le k_i(\psi)}) \cup \{\psi\} \cup D_{-i}\bigr).$$
   *Correctness:* If $\sigma \models D_1 \cup D_2$, then every prefix $(D_i \cap X_i^{\le k}) \cup D_{-i} \subseteq D_1 \cup D_2$ is consistent. Since $\{X_i^k\}_{k=1}^{m_i}$ partitions $X_i$, maximality of $D_i \cap X_i^k$ at every level $k$ is equivalent to inconsistency of $(D_i \cap X_i^{\le k_i(\psi)}) \cup \{\psi\} \cup D_{-i}$ for every $\psi \in X_i \setminus D_i$ (there are at most $|X_1| + |X_2|$ pairs $(i, \psi)$). Note that checking $(D_i \cap X_i^{\le k_i(\psi)}) \cup \{\psi\} \cup D_{-i}$ rather than $D_i \cup \{\psi\} \cup D_{-i}$ is essential, because higher-index formulas in $D_i^{>k_i(\psi)}$ can conflict with $\psi$ even when the prefix does not (witnessed in `verify.py` on $X_1 = \{\{p\},\{a\},\{b\}\}$, $X_2 = \{\{(a \land b) \to c\}, \{\neg c\}\}$, where $D_1 = \{p, b\}, D_2 = \{(a\land b)\to c, \neg c\}$ satisfies consistency and maximality against $D_1 \cup D_2$ yet fails Definition 2(3) at level 2).

3. **$L_1 = \{(G, S_1, S_2) : S_1 \subseteq X_1 \land S_2 \subseteq X_2 \land F_1(G) \subseteq S_1 \land F_2(G) \subseteq S_2\} \in \Sigma_2^p$.**
   By Lemma 0, $\gamma(G) \ne \emptyset$, so $\phi \notin F_i(G) \iff \exists (D_1, D_2) \in \gamma(G)$ with $\phi \notin D_i$. Check $S_1 \subseteq X_1$ and $S_2 \subseteq X_2$ in polynomial time (reject if false). Let $U = \{(i, \phi) : i \in \{1,2\},\; \phi \in X_i \setminus S_i\}$, so $|U| \le |X_1| + |X_2|$. Then $L_1$ holds iff there exist:
   - $k \in \{0, \dots, M\}$ and a truth assignment $\tau_0$,
   - for each $u = (i, \phi) \in U$, a pair $(D_{1,u}, D_{2,u})$ with $X_1^{\le k} \cup (X_1 \cap X_2) \subseteq D_{1,u} \subseteq X_1$, $X_2^{\le k} \cup (X_1 \cap X_2) \subseteq D_{2,u} \subseteq X_2$, $\phi \notin D_{i,u}$, and a truth assignment $\sigma_u$,

   such that for all truth assignments $\tau_1$, all $u \in U$, all $i' \in \{1, 2\}$, all $\psi \in X_{i'} \setminus D_{i',u}$, and all truth assignments $\tau$:
   - $\tau_0 \models C_k$,
   - $k = M \lor \tau_1 \not\models C_{k+1}$,
   - $\sigma_u \models D_{1,u} \cup D_{2,u}$, and
   - $\tau \not\models (D_{i',u} \cap X_{i'}^{\le k_{i'}(\psi)}) \cup \{\psi\} \cup D_{-i',u}$.

   The existential witness has polynomial size (at most $|X_1| + |X_2|$ deals and assignments), and the universally quantified matrix is polynomial-time checkable. Even when $U = \emptyset$, the first two clauses force $k = \pi_{\max}^G$ and the remaining clauses hold vacuously, matching $F_i(G) \subseteq X_i = S_i$. Pulling all existential quantifiers ahead of all universal quantifiers yields $L_1 \in \Sigma_2^p$, eliminating Theorem 9's sequential $\mathrm{P}^{\Sigma_2^p}$ loop.

4. **$L_2 = \{(G, S_1, S_2) : S_1 \subseteq F_1(G) \land S_2 \subseteq F_2(G)\} \in \Pi_2^p$.**
   Consider the complement $\overline{L_2}$: it holds iff there exist $i \in \{1, 2\}$, $\phi \in S_i$, $k \in \{0, \dots, M\}$, $D_1, D_2$, and truth assignments $\tau_0, \sigma$ such that $X_1^{\le k} \cup (X_1 \cap X_2) \subseteq D_1 \subseteq X_1$, $X_2^{\le k} \cup (X_1 \cap X_2) \subseteq D_2 \subseteq X_2$, $\phi \notin D_i$, $\tau_0 \models C_k$, $\sigma \models D_1 \cup D_2$, and for all $\tau_1, i' \in \{1,2\}, \psi \in X_{i'} \setminus D_{i'}, \tau$:
   $$[k = M \lor \tau_1 \not\models C_{k+1}] \;\land\; [\tau \not\models (D_{i'} \cap X_{i'}^{\le k_{i'}(\psi)}) \cup \{\psi\} \cup D_{-i'}].$$
   *Edge cases:* If $S_i \not\subseteq X_i$, picking any $\phi \in S_i \setminus X_i$ and any $(D_1, D_2) \in \gamma(G)$ (which exists by Lemma 0 and satisfies $D_i \subseteq X_i$) yields $\phi \notin D_i$, so $\overline{L_2}$ holds and $L_2$ correctly rejects. If $S_1 = S_2 = \emptyset$, no $\phi \in S_i$ exists, so $\overline{L_2}$ is false and $L_2$ holds. Since $\overline{L_2} \in \Sigma_2^p$, we have $L_2 \in \Pi_2^p$.

5. **Conclusion.** $(S_1, S_2) = F(G) \iff (G, S_1, S_2) \in L_1 \cap L_2 \in \mathbf{DP_2}$. For Theorem B, fixing $(i, \phi)$ in the $\overline{L_2}$ formula shows $\phi \notin F_i(G) \in \Sigma_2^p$, hence $\phi \in F_i(G) \in \Pi_2^p$. $\square$

---

## 4. Proof of Lower Bounds ($\mathbf{DP_2}$-Hardness and $\Pi_2^p$-Hardness)

**Complete problem.** Let $\mathrm{QBF}_{2,\forall} = \{\forall X \exists W\, \phi_1(X, W) \text{ true}\}$ ($\Pi_2^p$-complete) and $\mathrm{QBF}_{2,\exists} = \{\exists Y \forall Z\, \phi_2(Y, Z) \text{ true}\}$ ($\Sigma_2^p$-complete), allowing any of $X, W, Y, Z$ to be empty and $\phi_1, \phi_2 \in \{\bot, \top\}$. Their product
$$\mathrm{QBF}_{2,\forall} \times \mathrm{QBF}_{2,\exists} = \{(Q_1, Q_2) : Q_1 \in \mathrm{QBF}_{2,\forall} \land Q_2 \in \mathrm{QBF}_{2,\exists}\}$$
is $\mathbf{DP_2}$-complete: membership is immediate from $\Pi_2^p \wedge \Sigma_2^p = \mathbf{DP_2}$, and for any $A = A_1 \cap A_2$ with $A_1 \in \Sigma_2^p, A_2 \in \Pi_2^p$, applying the standard polynomial-time reductions $x \mapsto Q_1(x) \in \mathrm{QBF}_{2,\forall}$ for $A_2$ and $x \mapsto Q_2(x) \in \mathrm{QBF}_{2,\exists}$ for $A_1$ gives $x \in A \iff (Q_1(x), Q_2(x)) \in \mathrm{QBF}_{2,\forall} \times \mathrm{QBF}_{2,\exists}$.

**Reduction.** Given $(Q_1, Q_2) = (\forall X \exists W\,\phi_1(X, W),\; \exists Y \forall Z\,\phi_2(Y, Z))$, rename variables in polynomial time so that $X, W, Y, Z$ are pairwise disjoint and disjoint from nine fresh propositional atoms $p, s_1, a_1, t_1, x_0, s_2, a_2, t_2, y_0$. Set
$$X' = \{x_0\} \cup X, \quad U_1 = X' \cup \{s_1\}, \quad Y' = \{y_0\} \cup Y, \quad U_2 = Y' \cup \{s_2\},$$
and define
$$\psi_1 = t_1 \land \bigl((a_1 \land s_1) \to (x_0 \to \phi_1(X, W))\bigr), \qquad \psi_2 = t_2 \land \bigl((a_2 \land s_2) \to (y_0 \to \neg\phi_2(Y, Z))\bigr).$$
Construct the 2-level bargaining game $G = ((X_1, \succcurlyeq_1), (X_2, \succcurlyeq_2))$ with:
- $X_1^1 = \{p\}$, $\quad X_1^2 = U_1 \cup \{a_1\} \cup U_2 \cup \{a_2\}$,
- $X_2^1 = \{\psi_1, \psi_2\}$, $\quad X_2^2 = \{\neg v : v \in U_1\} \cup \{\neg v : v \in U_2\}$,

and target strategy profile $(S_1, S_2) = (\{p, a_1\},\; \{\psi_1, \psi_2\})$. This construction runs in polynomial time.

**Step 1: $G$ is a valid bargaining game (Definition 1).**
- *Syntactic distinctness and disjointness:* $X_1$ consists of distinct positive atoms; $X_2$ contains $\psi_1 \ne \psi_2$ (distinguished by $t_1, t_2$) and distinct negated atoms; $X_1 \cap X_2 = \emptyset$.
- *Consistency:* $X_1$ is satisfied by setting all atoms to $1$. $X_2$ is satisfied by setting $t_1 = t_2 = 1$, $a_1 = a_2 = 0$, and every $v \in U_1 \cup U_2$ to $0$.
- *Logical constraint `(LC)` for all $n \ge 0$:* For a 2-level partition $X_i = X_i^1 \cup X_i^2$, `(LC)` holds for all $n \ge 0$ iff $X_i$ contains no tautology and $X_i^1 \not\vdash \psi$ for every $\psi \in X_i^2$. (Indeed, if $\phi_1, \dots, \phi_n \vdash \psi$ with $\psi \in X_i^1$, then $\psi \succcurlyeq_i \phi_k$ for all $k$ [and $n \ge 1$ since $\psi$ is not a tautology]; if $\psi \in X_i^2$, then not all $\phi_k$ can lie in $X_i^1$ [since $X_i^1 \not\vdash \psi$], so some $\phi_k \in X_i^2$, giving $\psi \approx_i \phi_k$.) *(If `(LC)` were read only for $n \ge 1$, tautologies in $X_i^1$ would also be allowed; our gadget has zero tautologies, so it satisfies both readings.)*
  - No formula in $X_1 \cup X_2$ is a tautology (each atom/negated atom is falsifiable, and $\psi_j$ fails when $t_j = 0$).
  - For $X_1$: $p$ does not occur in $X_1^2$, so setting $p = 1$ and $v = 0$ shows $X_1^1 \not\vdash v$ for every $v \in X_1^2$.
  - For $X_2$: setting $t_1 = t_2 = 1$, $a_1 = a_2 = 0$, and every $v \in U_1 \cup U_2$ to $1$ satisfies $X_2^1 = \{\psi_1, \psi_2\}$ while falsifying every literal $\neg v \in X_2^2$.

  This argument holds unchanged even when $X = W = Y = Z = \emptyset$ and $\phi_1, \phi_2 \in \{\bot, \top\}$.

**Step 2: Core and decoupling.**
Setting $p = t_1 = t_2 = 1$ and $a_1 = a_2 = 0$ satisfies $X_1^1 \cup X_2^1$, while $X_1^{\le 2} \cup X_2^{\le 2}$ contains $\{s_1, \neg s_1\}$. By Lemma 2, $\pi_{\max}^G = 1$, the core is $(\Phi_1, \Phi_2) = (\{p\}, \{\psi_1, \psi_2\})$, and $\gamma(G) = \{(D_1, D_2) \in \Omega(G) : p \in D_1,\; \psi_1, \psi_2 \in D_2\}$.

The variable sets of $\{p\}$, Gadget 1 ($\{\psi_1\}, U_1 \cup \{a_1\}, \{\neg v : v \in U_1\}$), and Gadget 2 ($\{\psi_2\}, U_2 \cup \{a_2\}, \{\neg v : v \in U_2\}$) are pairwise disjoint. Therefore, for $(D_1, D_2)$ containing $(\{p\}, \{\psi_1, \psi_2\})$, both consistency of $D_1 \cup D_2$ and level-2 maximality (Definition 2(3)) decouple completely across Gadget 1 and Gadget 2.

**Step 3: Exact characterization of Gadget 1 in $\gamma(G)$.**
Let $(D_1^{(1)}, D_2^{(1)})$ denote the Gadget-1 restriction of $(D_1, D_2) \in \gamma(G)$, with $\psi_1 \in D_2^{(1)}$, $D_1^{(1)} \subseteq U_1 \cup \{a_1\}$, and $D_2^{(1)} \subseteq \{\psi_1\} \cup \{\neg v : v \in U_1\}$.

- For every $v \in U_1$, consistency forbids having both $v \in D_1^{(1)}$ and $\neg v \in D_2^{(1)}$. Conversely, if both were omitted, then adding $v$ to $D_1^{(1)}$ and adding $\neg v$ to $D_2^{(1)}$ would both have to be inconsistent with $D_1^{(1)} \cup D_2^{(1)}$, forcing $D_1^{(1)} \cup D_2^{(1)} \vdash \neg v$ and $D_1^{(1)} \cup D_2^{(1)} \vdash v$, contradicting consistency. Thus $(D_1^{(1)}, D_2^{(1)})$ induces a unique total assignment $\alpha : U_1 \to \{0, 1\}$ with $v \in D_1^{(1)} \iff \alpha(v) = 1 \iff \neg v \notin D_2^{(1)}$.
- Let $B_\alpha = \{\psi_1\} \cup \{v \in U_1 : \alpha(v) = 1\} \cup \{\neg v : v \in U_1,\; \alpha(v) = 0\}$. Note $B_\alpha$ is always consistent (extend $\alpha$ by $t_1 = 1, a_1 = 0$, and arbitrary $W$). By maximality of $D_1^{(1)}$ at level 2, $a_1 \in D_1^{(1)}$ iff $B_\alpha \cup \{a_1\}$ is consistent, which holds iff
  $$\exists W:\; \bigl(\alpha(s_1) = 1 \implies (\alpha(x_0) = 1 \implies \phi_1(\alpha|_X, W) = 1)\bigr).$$
- **Converse:** For *every* total assignment $\alpha : U_1 \to \{0, 1\}$, set $D_1(\alpha) = \{v \in U_1 : \alpha(v) = 1\} \cup (\{a_1\} \text{ if } B_\alpha \cup \{a_1\} \text{ consistent})$ and $D_2(\alpha) = \{\psi_1\} \cup \{\neg v : v \in U_1,\; \alpha(v) = 0\}$. Then $D_1(\alpha) \cup D_2(\alpha)$ is consistent (if $a_1 \in D_1(\alpha)$, by assumption; otherwise $B_\alpha$ is satisfied with $t_1 = 1, a_1 = 0$), every omitted $v \in U_1$ is blocked by $\neg v \in D_2(\alpha)$, every omitted $\neg v$ is blocked by $v \in D_1(\alpha)$, and if $a_1$ is omitted it is blocked by $B_\alpha \subseteq D_1(\alpha) \cup D_2(\alpha)$. Hence $(D_1(\alpha), D_2(\alpha))$ is a valid Gadget-1 component of a deal in $\gamma(G)$.

Consequently, intersecting over all $\alpha : U_1 \to \{0, 1\}$:
1. For every $v \in U_1$, choosing $\alpha(v) = 0$ excludes $v$ from $F_1(G)$ and choosing $\alpha(v) = 1$ excludes $\neg v$ from $F_2(G)$.
2. $a_1 \in F_1(G)$ iff $B_\alpha \cup \{a_1\}$ is consistent for every $\alpha : U_1 \to \{0, 1\}$. Whenever $\alpha(s_1) = 0$ or $\alpha(x_0) = 0$, $B_\alpha \cup \{a_1\}$ is trivially consistent (even if $\phi_1$ is unsatisfiable, note `x_0 = 0` witnesses consistency); when $\alpha(s_1) = \alpha(x_0) = 1$, consistency is $\exists W\,\phi_1(\alpha|_X, W)$. Therefore
   $$a_1 \in F_1(G) \iff \forall \alpha|_X\,\exists W\,\phi_1(\alpha|_X, W) \iff Q_1 \text{ is true}.$$
   (This remains exact when $X = \emptyset$ and/or $W = \emptyset$.)

**Step 4: Combining both gadgets.**
By the identical argument on Gadget 2 (with $\neg\phi_2$ in place of $\phi_1$, noting $\forall Y \exists Z\,\neg\phi_2(Y, Z) \equiv \neg Q_2$):
- For every $v \in U_2$, $v \notin F_1(G)$ and $\neg v \notin F_2(G)$.
- $a_2 \in F_1(G) \iff \neg Q_2 \text{ is true}$, i.e., $a_2 \notin F_1(G) \iff Q_2 \text{ is true}$.

Since $p \in \Phi_1 \subseteq F_1(G)$ and $\psi_1, \psi_2 \in \Phi_2 \subseteq F_2(G)$, we obtain unconditionally:
$$F_2(G) = \{\psi_1, \psi_2\} = S_2, \qquad F_1(G) = \{p\} \cup \bigl(\{a_1\} \text{ if } Q_1\bigr) \cup \bigl(\{a_2\} \text{ if } \neg Q_2\bigr).$$
Therefore $(S_1, S_2) = F(G) \iff Q_1 \land Q_2$ (with $L_1 \iff Q_2$ and $L_2 \iff Q_1$). This proves Theorem A.

For Theorem B ($\Pi_2^p$-hardness of $\phi \in F_i(G)$), apply Gadget 1 alone ($X_1^1 = \{p\}, X_1^2 = U_1 \cup \{a_1\}, X_2^1 = \{\psi_1\}, X_2^2 = \{\neg v : v \in U_1\}$) to any $Q_1 \in \mathrm{QBF}_{2,\forall}$ and query $a_1 \in F_1(G)$; Step 3 gives $a_1 \in F_1(G) \iff Q_1$ is true. $\square$
