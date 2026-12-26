---
title: "PSPACE-Completeness of the Realization Problem for Common-Knowledge and Public-Announcement Logics on Knowledge Structures"
source: "Kaile Su, Abdul Sattar, Guanfeng Lv, and Yan Zhang, Variable Forgetting in Reasoning about Knowledge, Journal of Artificial Intelligence Research 35 (2009), pp. 677-716 (Section 6, p. 703)"
status: reported
outcome: proved
owner: scout-4
updated: 2026-12-26T01:43:15Z
vor_url: https://jair.org/index.php/jair/article/view/10619
vor_pdf_url: https://jair.org/index.php/jair/article/download/10619/25397
vor_pdf_sha256: 5232e3c9470e157d46da08cf80663a7852cdc977f593041ee0dce89ca02a9b87
license: "© 2009 AI Access Foundation. All rights reserved. (JAIR diamond open access)"
identifiers: [doi:10.1613/jair.2750, jair:10619, arxiv:1401.3472]
---

# Open Problem Statement (Verbatim)

From Kaile Su, Abdul Sattar, Guanfeng Lv, and Yan Zhang, *Variable Forgetting in Reasoning about Knowledge*, *Journal of Artificial Intelligence Research* **35** (2009), pp. 677–716 (`Submitted 11/08; published 08/09`), Section 6 (*Complexity Results*), p. 703:

> By Remark 29, we can see that, for the language of formulas in $\mathcal{PAL}_n$ without common knowledge operators, the realization problem can be reduced to the problem of validness problem of quantified Boolean formulas, and hence is PSPACE-complete by Proposition 30. We conjecture that the realization problem is also PSPACE-complete for $\mathcal{L}_n^C$ and $\mathcal{PAL}_n$.

# Key Definitions (Primary Source, §§2.3, 3.1, 5.1–5.2, 6)

- **Knowledge structure (Definition 8, p. 683):** An $n$-agent knowledge structure is a tuple $F = (V, \Gamma, O_1, \dots, O_n)$, where $V$ is a finite set of propositional variables, $\Gamma$ is a consistent finite set of propositional formulas over $V$, and $O_i \subseteq V$ is the set of observable variables for agent $i \in A = \{1, \dots, n\}$. A *state* of $F$ is an assignment (equivalently subset) $s \subseteq V$ satisfying every formula in $\Gamma$.
- **Group indistinguishability relation (p. 683):** For $\Delta \subseteq A$, let $V_\Delta = \{O_i \mid i \in \Delta\}$. Define $E_{V_\Delta}$ on states of $F$ by $(s, s') \in E_{V_\Delta}$ iff there exists $i \in \Delta$ such that $s \cap O_i = s' \cap O_i$. Let $E_{V_\Delta}^*$ denote its (reflexive-)transitive closure.
- **Languages $\mathcal{L}_n$, $\mathcal{L}_n^C$, $\mathcal{PAL}_n$ (pp. 682, 697):**
  - $\mathcal{L}_n$ has atoms $p \in V$, Boolean connectives $\neg, \land$ (and standard derived $\lor, \Rightarrow, \Leftrightarrow$), and $K_i \phi$ ($i \in A$).
  - $\mathcal{L}_n^C$ adds common-knowledge modalities $C_\Delta \phi$ ($\Delta \subseteq A$).
  - $\mathcal{PAL}_n$ adds public-announcement modalities $[\phi]\psi$ on top of $\mathcal{L}_n^C$:
    $$\phi ::= p \mid \neg \phi \mid \phi \land \psi \mid K_i \phi \mid C_\Delta \phi \mid [\phi]\psi.$$
- **Semantics (Definition 9, p. 683; §5.2, p. 697):** For a state $s$ of $F$:
  - $(F, s) \models p$ iff $p \in s$; Boolean connectives are standard.
  - $(F, s) \models K_i \alpha$ iff $(F, s') \models \alpha$ for all states $s'$ of $F$ with $s' \cap O_i = s \cap O_i$.
  - $(F, s) \models C_\Delta \alpha$ iff $(F, s') \models \alpha$ for all states $s'$ of $F$ with $(s, s') \in E_{V_\Delta}^*$.
  - $(F, s) \models [\phi]\psi$ iff $(F, s) \models \phi$ implies $(F \mid \phi, s) \models \psi$, where $F \mid \phi$ has the same $V$ and $(O_1, \dots, O_n)$ and state set $\{s' \text{ state of } F \mid (F, s') \models \phi\}$ (equivalently $\Gamma$ replaced by a propositional formula $\theta$ over $V$ characterizing that state set).
- **Realization problem (§3.1, p. 683; §6, p. 700):** Given a knowledge structure $F$ and a formula $\alpha \in \mathcal{L}$, decide whether $F \models \alpha$, i.e., whether $(F, s) \models \alpha$ holds for every state $s$ of $F$.

# Verdict Summary

**`PROVED` (YES):** The conjecture is true. For every $n \ge 2$, the realization problem is **$\mathrm{PSPACE}$-complete** for both $\mathcal{L}_n^C$ and $\mathcal{PAL}_n$ (and remains in $\mathrm{PSPACE}$ for $n = 1$ and for arbitrary $n$ given as part of the input).

See [PROOF.md](PROOF.md) for the complete self-contained proof:
- **Theorem 1 ($\mathrm{PSPACE}$ upper bound):** A deterministic recursive procedure $(\mathrm{Alive}, \mathrm{Reach}, \mathrm{Eval})$ decides $F \models \phi$ for all $(F, \phi)$ in $\mathcal{PAL}_n$ (hence also $\mathcal{L}_n^C$) using stack space $O(|\phi|^2 \log |\phi| + |\phi|\,|V|^2) + O(|F|)$ without explicitly materializing the $2^{|V|}$-size Kripke structure or exponentially large announcement formulas/BDDs. A strict potential $\Phi(L, \chi) = |\chi| + \sum_{r=1}^{|L|} |\psi_r|$ bounds active `Eval` recursion depth by $|\phi|$, and Savitch-style reachability handles arbitrarily nested $C_\Delta$ operators inside and outside announcements (using per-frame announcement lists to avoid aliasing when `Alive` recurses into earlier announcements that themselves contain $[\psi']$).
- **Theorem 2 ($\mathrm{PSPACE}$ lower bound for fixed $n = 2$):** A self-contained polynomial-time reduction from TQBF constructs a $2$-agent knowledge structure $F_m = (V_m, \{\theta_m\}, O_1, O_2)$ with $|V_m| = 4m + 1$, $|\theta_m| = O(m^2)$ (both as a propositional formula/CNF and as a BDD), and an $\mathcal{L}_2$-formula $\Phi_m$ of size $O(m) + |A|$ such that $F_m \models \Phi_m$ iff the input TQBF is true. Setting $O_3 = \dots = O_n = \emptyset$ yields $\mathrm{PSPACE}$-hardness for $\mathcal{L}_n$, $\mathcal{L}_n^C$, and $\mathcal{PAL}_n$ for every $n \ge 2$ (and for variable $n$).

## Scope and Non-Claims

Settles the exact conjecture in Section 6 (p. 703) for all $n \ge 2$ (and variable $n$). Part 1 ($\mathrm{PSPACE}$ membership) also holds for $n = 1$, while $\mathcal{L}_1$- and $\mathcal{L}_1^C$-realization are $\mathrm{coNP}$-complete; $\mathrm{PSPACE}$-completeness of $\mathcal{PAL}_1$ is not claimed. Does not address $\mathrm{APAL}$, ontic-change/action-model $\mathrm{DEL}$ with common knowledge, non-$S5$ belief structures with common knowledge, satisfiability, or tractable fragments.

## Verification

```bash
.venv/bin/python -B -W error -u targets/su-jair2750-epistemic-realization-pspace/verify.py
```
