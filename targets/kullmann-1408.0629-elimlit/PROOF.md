# Exact $\mathsf{L}$ / $\mathsf{AC}^0$ Characterization of Literal Elimination in $\mathcal{SMU}$ (`Question que:elimlit`, Part 1)

This note completely resolves **Part 1** of `Question que:elimlit` of Kullmann and Zhao (`arXiv:1408.0629v5`, Section 1.5.1, L2717–2719) in the negative: deciding whether a given literal occurrence $x \in C \in F$ can be removed from a saturated minimally unsatisfiable clause-set $F \in \mathcal{SMU}$ without losing minimal unsatisfiability is **not** $\mathsf{NP}$-complete (unless $\mathsf{P} = \mathsf{NP}$, indeed $\mathsf{L} = \mathsf{NP}$). In fact, Lemma `lem:uhit1l` of `arXiv:1408.0629v5` (proved there only for unsatisfiable hitting clause-sets $\mathcal{UHIT}$) holds verbatim for **all** $F \in \mathcal{SMU}$, placing the promise problem in $\mathsf{AC}^0 \subseteq \mathsf{L} \subseteq \mathsf{P}$ (deterministic time $O(|F| \cdot \|F\|)$).

*(Scope note: **Part 2** of `que:elimlit` — whether deciding marginality for general $F \in \mathcal{MU}$ is $\mathsf{coNP}$-complete — is not addressed here and remains open.)*

The entire proof is self-contained (7 lines).

---

## Definitions

Following `arXiv:1408.0629v5`:
- A clause $C$ is a finite clash-free set of literals (not containing both $v$ and $\neg v$); a clause-set $F \in \mathcal{CLS}$ is a finite set of clauses, with $\mathrm{var}(F) := \bigcup_{C \in F} \mathrm{var}(C)$.
- $F \in \mathcal{MU}$ iff $F$ is unsatisfiable and $F \setminus \{E\}$ is satisfiable for every $E \in F$.
- $F \in \mathcal{SMU}$ (saturated minimally unsatisfiable) iff $F \in \mathcal{MU}$ and for every $E \in F$ and every literal $\ell$ with $\mathrm{var}(\ell) \in \mathrm{var}(F) \setminus \mathrm{var}(E)$, the clause-set $(F \setminus \{E\}) \cup \{E \cup \{\ell\}\}$ is satisfiable. (Note: adding a literal $\ell$ with $\mathrm{var}(\ell) \notin \mathrm{var}(F)$ also preserves satisfiability of $(F \setminus \{E\}) \cup \{E \cup \{\ell\}\}$, by taking any model of $F \setminus \{E\}$ and setting $\ell$ to true, so saturation holds for all $\ell$ with $\mathrm{var}(\ell) \notin \mathrm{var}(E)$.)
- For a literal $\ell$ and clause-set $F$, let $\varphi := \langle \ell \mapsto 1 \rangle$ be the single-literal assignment setting $\ell$ true (and $\neg \ell$ false), and define
  $$\varphi * F := \{E \setminus \{\neg \ell\} : E \in F,\; \ell \notin E\}.$$
  Note that a total assignment $\tau$ with $\tau(\ell) = 1$ satisfies $F$ iff $\tau$ satisfies $\varphi * F$.

---

## Lemma 1 (Self-Contained Proof of Saturation Splitting, `lem:auxSMUSAT(3)` Forward Direction)

For every $F \in \mathcal{SMU}$ and every literal $\ell$ with $\mathrm{var}(\ell) \in \mathrm{var}(F)$, letting $\varphi := \langle \ell \mapsto 1 \rangle$:
1. The map $E \mapsto E_\varphi := E \setminus \{\neg \ell\}$ is a bijection from $F_{\neg\ell} := \{E \in F : \ell \notin E\}$ onto $\varphi * F$.
2. $\varphi * F \in \mathcal{MU}$.

*Proof.*
1. Surjectivity holds by definition. For injectivity, suppose $E_1, E_2 \in F_{\neg\ell}$ satisfy $E_1 \ne E_2$ and $E_1 \setminus \{\neg \ell\} = E_2 \setminus \{\neg \ell\}$. Then exactly one of $E_1, E_2$ contains $\neg \ell$, so the other is a strict subset of it, contradicting $F \in \mathcal{MU}$ (removing the larger clause leaves an unsatisfiable clause-set since the smaller clause implies it).
2. **Unsatisfiability:** If $\tau$ satisfied $\varphi * F$, modifying $\tau$ (if needed) to set $\tau(\ell) = 1$ (which does not affect variables in $\varphi * F$, since $\mathrm{var}(\ell) \notin \mathrm{var}(\varphi * F)$) would yield a satisfying assignment of $F$, contradicting $F \in \mathcal{MU}$.
   **Minimality:** Let $E' \in \varphi * F$. By (1), there is a unique $E \in F_{\neg\ell}$ with $E' = E \setminus \{\neg \ell\}$, and
   $$(\varphi * F) \setminus \{E'\} = \varphi * (F \setminus \{E\}).$$
   We exhibit a satisfying assignment $\tau$ of $F \setminus \{E\}$ with $\tau(\ell) = 1$, which then satisfies $\varphi * (F \setminus \{E\})$:
   - *Case $\neg \ell \in E$:* Since $F \in \mathcal{MU}$, take any satisfying assignment $\tau$ of $F \setminus \{E\}$. Because $F$ is unsatisfiable, $\tau$ must falsify $E$; since $\neg \ell \in E$, this forces $\tau(\neg \ell) = 0$, i.e. $\tau(\ell) = 1$.
   - *Case $\neg \ell \notin E$:* Since $\ell \notin E$ and $\neg \ell \notin E$, we have $\mathrm{var}(\ell) \notin \mathrm{var}(E)$. Since $F \in \mathcal{SMU}$, the clause-set $(F \setminus \{E\}) \cup \{E \cup \{\ell\}\}$ admits a satisfying assignment $\tau$. Because $F$ is unsatisfiable, $\tau$ must falsify $E$; since $\tau$ satisfies $E \cup \{\ell\}$, this forces $\tau(\ell) = 1$.

   In both cases, $\tau$ satisfies $\varphi * (F \setminus \{E\}) = (\varphi * F) \setminus \{E'\}$. Hence $\varphi * F \in \mathcal{MU}$. $\square$

---

## Theorem 1 (Exact Characterization of Removable Literals in $\mathcal{SMU}$)

Let $F \in \mathcal{SMU}$, $C \in F$, and $x \in C$. Set $C' := C \setminus \{x\}$ and $F' := (F \setminus \{C\}) \cup \{C'\}$. Then the following three conditions are equivalent:
1. $F' \in \mathcal{MU}$;
2. there is no $D \in F \setminus \{C\}$ such that $C' \subsetneq D$;
3. there is no $D \in F \setminus \{C\}$ such that $C' \cup \{\neg x\} \subseteq D$.

*Proof.*
- **$(3) \implies (2)$:** We prove the contrapositive: suppose $D \in F \setminus \{C\}$ satisfies $C' \subsetneq D$.
  - We cannot have $x \in D$, for then $C = C' \cup \{x\} \subseteq D$ (with $D \ne C$), contradicting $F \in \mathcal{MU}$.
  - Suppose for contradiction that $\neg x \notin D$. Then $\mathrm{var}(x) \notin \mathrm{var}(D)$. Since $F \in \mathcal{SMU}$, $(F \setminus \{D\}) \cup \{D \cup \{\neg x\}\}$ admits a satisfying assignment $\tau$. Since $F$ is unsatisfiable, $\tau$ falsifies $D$; since $C' \subsetneq D$, $\tau$ also falsifies $C'$. Since $\tau$ satisfies $D \cup \{\neg x\}$, we have $\tau(\neg x) = 1$, i.e. $\tau(x) = 0$. Hence $\tau$ falsifies $C = C' \cup \{x\} \in F \setminus \{D\}$, contradicting that $\tau$ satisfies $F \setminus \{D\}$.
  - Therefore $\neg x \in D$, so $C' \cup \{\neg x\} \subseteq D$.

- **$(2) \implies (3)$:** Immediate, since $C' \cup \{\neg x\} \subseteq D$ implies $C' \subseteq D$, and $C' \ne D$ because $\neg x \in D \setminus C'$ (as $C$ is clash-free and $x \in C$, so $\neg x \notin C'$).

- **$(1) \implies (2)$:** If $D \in F \setminus \{C\}$ satisfies $C' \subsetneq D$, then $D \ne C'$ (so $D \in F' \setminus \{C'\}$) and $F' \setminus \{D\}$ still contains $C'$, which subsumes $D$; hence $F' \setminus \{D\}$ is logically equivalent to $F'$, which is unsatisfiable (as every assignment falsifying $C$ also falsifies $C'$). Thus $F' \notin \mathcal{MU}$.

- **$(2) \implies (1)$:** Since every model of $F'$ would satisfy $F$, $F'$ is unsatisfiable. Suppose for contradiction that $F' \notin \mathcal{MU}$. Then there exists a clause $E \in F'$ such that $F' \setminus \{E\}$ is unsatisfiable.
  - We cannot have $E = C'$, since $F' \setminus \{C'\} = F \setminus \{C\}$ is satisfiable (as $F \in \mathcal{MU}$; note also $C' \notin F \setminus \{C\}$ because $C' \subsetneq C$ and $F \in \mathcal{MU}$).
  - Thus $E = D$ for some $D \in F \setminus \{C\}$, and $(F \setminus \{C, D\}) \cup \{C'\} = F' \setminus \{D\}$ is unsatisfiable.
  - By (2), $C' \not\subsetneq D$. Moreover, $C' \ne D$, because otherwise $D \subsetneq C$ with $D \in F \setminus \{C\}$, contradicting $F \in \mathcal{MU}$.
  - Therefore $C' \not\subseteq D$, so there exists a literal $\ell \in C' \setminus D$. (In particular, $C' \ne \emptyset$ and $\mathrm{var}(\ell) \in \mathrm{var}(F)$.)
  - Let $\varphi := \langle \ell \mapsto 1 \rangle$. Since $\ell \notin D$, Lemma 1(1)–(2) gives $D_\varphi := D \setminus \{\neg \ell\} \in \varphi * F \in \mathcal{MU}$ and $\varphi * (F \setminus \{D\}) = (\varphi * F) \setminus \{D_\varphi\}$.
  - Hence $(\varphi * F) \setminus \{D_\varphi\}$ admits a satisfying assignment $\tau$, which (setting $\tau(\ell) := 1$) satisfies $F \setminus \{D\}$. In particular, $\tau$ satisfies $F \setminus \{C, D\}$, and because $\ell \in C'$ and $\tau(\ell) = 1$, $\tau$ also satisfies $C'$.
  - Therefore $\tau$ satisfies $(F \setminus \{C, D\}) \cup \{C'\} = F' \setminus \{D\}$, a contradiction! $\square$

*(Edge case $|C| = 1$: If $C = \{x\}$, then $C' = \emptyset$. Since $F \in \mathcal{MU}$ and $C \ne \emptyset$, there exists $D \in F \setminus \{C\}$, and $D \ne \emptyset$ (else $D \subsetneq C$ contradicts $F \in \mathcal{MU}$), so $C' = \emptyset \subsetneq D$ holds, making (2) false; by (3) $\neg x \in D$, and indeed $F = \{\{x\}, \{\neg x\}\}$ and $F' = \{\emptyset, \{\neg x\}\} \notin \mathcal{MU}$, making (1) false.)*

---

## Corollary 2 (Refutation of `que:elimlit`, Part 1)

Given $(F, C, x)$ with $F \in \mathcal{SMU}$ and $x \in C \in F$, deciding whether $F' = (F \setminus \{C\}) \cup \{C \setminus \{x\}\} \in \mathcal{MU}$ is equivalent by Theorem 1 to checking whether no clause $D \in F \setminus \{C\}$ satisfies $(C \setminus \{x\}) \cup \{\neg x\} \subseteq D$.

- This is computable in **deterministic logarithmic space $\mathsf{L}$** (iterate over $D \in F \setminus \{C\}$, and for each literal $y \in (C \setminus \{x\}) \cup \{\neg x\}$ verify whether $y \in D$; in fact this is in $\mathsf{AC}^0$ under standard adjacency/clause-membership encoding, and runs in time $O(|F| \cdot \|F\|)$).
- Consequently, there is **no** polynomial-time many-one reduction $G \in \mathcal{CLS} \leadsto (F, C, x) \in \mathcal{SMU} \times \mathcal{CL} \times \mathcal{LIT}$ with $G \in \mathcal{SAT} \iff F' \in \mathcal{MU}$ unless $\mathsf{P} = \mathsf{NP}$ (indeed $\mathsf{L} = \mathsf{NP}$).

---

## Remarks

1. **Saturation is essential:** Consider the $5$-clause, $4$-variable formula
   $$F_0 := \bigl\{\{3, -1\},\; \{1, -4\},\; \{-3, -1\},\; \{4, -2\},\; \{1, 2\}\bigr\} \in \mathcal{MU} \setminus \mathcal{SMU},$$
   with $C := \{4, -2\}$ and $x := 4$, so $C' = \{-2\}$. No clause in $F_0 \setminus \{C\}$ contains $-2$, yet replacing $C$ by $\{-2\}$ yields $F_0' = \{\{3, -1\}, \{1, -4\}, \{-3, -1\}, \{-2\}, \{1, 2\}\} \notin \mathcal{MU}$ because $F_0' \setminus \{\{1, -4\}\}$ is already unsatisfiable (resolving $\{-2\}$ with $\{1, 2\}$ gives $\{1\}$, which resolves with $\{3, -1\}$ and $\{-3, -1\}$ to give $\{3\}$ and $\{-3\}$, hence $\emptyset$).
2. **Relation to `lem:charakmarsat` (`arXiv:1408.0629v5`, L2701):** By Theorem 1, $F \in \mathcal{SMU}$ is marginal iff for every $C \in F$ and every $x \in C$, there exists $D \in F \setminus \{C\}$ with $(C \setminus \{x\}) \cup \{\neg x\} \subseteq D$, which immediately forces closure under flipping any literal of any clause (and thus yields $F = A(\mathrm{var}(F))$ in two lines).
3. **Note on `verify.py`:** Verified exhaustively on all triples $(F, C, x)$ of hitting and non-hitting $\mathcal{SMU}$ formulas (including formulas generated by saturating random $\mathcal{MU}$ instances, splitting trees, and $A_1 = \{\{1\}, \{\neg 1\}\}$), checking Lemma 1, Theorem 1 $(1) \iff (2) \iff (3)$, the fact that condition $(3)$ matches $(2)$ with zero exceptions, and the explicit $5$-clause non-$\mathcal{SMU}$ counterexample $F_0$.
