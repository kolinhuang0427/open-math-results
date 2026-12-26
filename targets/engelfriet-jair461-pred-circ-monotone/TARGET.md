---
title: "Monotonicity vs. Downward Persistence in Full Predicate Circumscription"
source: "Joeri Engelfriet, Monotonicity and Persistence in Preferential Logics, Journal of Artificial Intelligence Research 8 (1998), pp. 1-21 (Section 3, p. 12)"
status: reported
outcome: proved
owner: scout-4
updated: 2026-12-26T02:09:10Z
vor_url: https://www.jair.org/index.php/jair/article/view/10200
vor_pdf_url: https://www.jair.org/index.php/jair/article/download/10200/24234
vor_pdf_sha256: b57d778741218feeb755b0c8c259e3a92add5f3eec357b298eb3ddf2eeef73ee
license: "© 1998 AI Access Foundation and Morgan Kaufmann Publishers. All rights reserved. (JAIR diamond open access)"
identifiers: [doi:10.1613/jair.461, jair:10200, arxiv:cs/9801102]
---

# Open Problem Statement (Verbatim)

From Joeri Engelfriet, *Monotonicity and Persistence in Preferential Logics*, *Journal of Artificial Intelligence Research* **8** (1998), pp. 1–21 (`Submitted 8/97; published 1/98`), Section 3 (*Respecting Monotonicity*), p. 12 (referring to Proposition 23, p. 11: *"only downward persistent formulae respect monotonicity"*):

> It is not possible to find the required formula $\varphi^M$ in (non-finite) circumscription in general: for infinite structures we are not in general able to express the number of elements, and we can not describe the entire extensions of predicates in general. Indeed, the above result does not hold for domain circumscription. It is still an open question whether it holds for predicate circumscription.

# Key Definitions (Primary Source, §§1, 2.3, 3, pp. 2, 7–8, 12)

- **First-order language $\mathcal{L}$ (§2.3, p. 7):** A standard first-order language $\mathcal{L}$ with a finite number of predicate symbols, including equality $=$, and no function or constant symbols.
- **Predicate circumscription of $P$ (Definition 12(1), p. 7):** Fix a predicate symbol $P \in \mathcal{L}$ of arity $d \ge 1$. For two $\mathcal{L}$-structures $M, N$, write $M \le_P N$ iff $\mathrm{dom}(M) = \mathrm{dom}(N)$, every predicate symbol $Q \in \mathcal{L} \setminus \{P\}$ has the same interpretation in $M$ and $N$, and $P^M \subseteq P^N$. A model $M$ is a *minimal model* of $\psi$ ($M \models_{\mathrm{PC}(P)} \psi$ in the sense of Definition 1) iff $M \models \psi$ and no $N \le_P M$ with $N \neq M$ satisfies $\psi$. Preferential entailment $\psi \models_{\mathrm{PC}(P)} \beta$ holds iff $\beta$ is true in every minimal model of $\psi$.
- **Downward persistence (Definition 2, p. 2):** A sentence $\varphi \in \mathcal{L}$ is *downward persistent* in $\mathrm{PC}(P)$ iff for all $\mathcal{L}$-structures $M, N$, $(M \models \varphi \text{ and } N \le_P M) \implies N \models \varphi$. (By Theorem 20(1), p. 10, this is equivalent to $\varphi$ being logically equivalent to a formula negative in $P$.)
- **Respecting monotonicity (Definition 13, p. 8):** A sentence $\varphi \in \mathcal{L}$ *respects monotonicity* in $\mathrm{PC}(P)$ iff for all sentences $\psi, \beta \in \mathcal{L}$,
  $$\psi \models_{\mathrm{PC}(P)} \beta \implies \psi \land \varphi \models_{\mathrm{PC}(P)} \beta.$$

# Verdict Summary

**`PROVED` (Complete Exact Dichotomy — NO for every non-monadic language $\mathcal{L}$, YES iff $\mathcal{L}$ is purely monadic):** See [PROOF.md](PROOF.md) for the complete self-contained proof characterizing every finite relational first-order language $\mathcal{L}$ with equality and a circumscribed predicate $P \in \mathcal{L}$ of arity $d \ge 1$:

- **Theorem 1 (Non-monadic $\mathcal{L}$ — counterexample, exact analog of Proposition 24):** Whenever $\mathcal{L}$ contains at least one predicate symbol $R$ of arity $k \ge 2$ (whether $R \neq P$ or $R = P$), there exists a sentence $\varphi \in \mathcal{L}$ that respects monotonicity in $\mathrm{PC}(P)$ yet is **not** downward persistent. Namely, $\varphi$ forces a nonempty strict dense linear order $<$ without endpoints on $R(x, y, \dots, y)$ (using $x \neq y \land P(x, y, \dots, y)$ when $R = P$), forces the diagonal $S(x) :\equiv P(x, \dots, x)$ to be dense and co-dense in $<$, and sets all remaining predicate patterns/symbols to $\emptyset$. By Cantor back-and-forth and Łoś–Vaught, $\varphi$ is complete in $\mathcal{L}$; it is not downward persistent (emptying $S$ violates $\varphi$); and it has no $\le_P$-minimal models of any cardinality (deleting one diagonal tuple $(a, \dots, a)$ preserves $\varphi$), so $\psi \land \varphi \models_{\mathrm{PC}(P)} \beta$ holds vacuously for every $\psi, \beta \in \mathcal{L}$.
- **Theorem 2 (Purely monadic $\mathcal{L}$):** Conversely, whenever every predicate symbol in $\mathcal{L} = \{=, P, U_1, \dots, U_t\}$ ($t \ge 0$) has arity $1$, **only** downward persistent sentences respect monotonicity in $\mathrm{PC}(P)$. Given $N \le_P M$ with $M \models \varphi$ and $N \not\models \varphi$, an explicit finite truncated-count shrinking (preserving $\mathrm{FO}_q$-types for $q = \mathrm{qd}(\varphi)$ via a $q$-round Ehrenfeucht–Fraïssé game) produces finite structures $N^* <_P M^*$ with $M^* \models \varphi$ and $N^* \not\models \varphi$, and Proposition 23's finite characteristic sentences $\psi = \varphi_{M^*} \lor \varphi_{N^*}$, $\beta = \varphi_{N^*}$ witness $\psi \models_{\mathrm{PC}(P)} \beta$ and $\psi \land \varphi \not\models_{\mathrm{PC}(P)} \beta$.

## Scope and Non-Claims

Settles the exact open question in Section 3 (p. 12) for all finite relational first-order languages $\mathcal{L}$ with equality and any circumscribed predicate $P \in \mathcal{L}$ of arity $d \ge 1$ (matching §2.3, p. 7 verbatim). In particular, the answer to Engelfriet's question *"whether it holds for predicate circumscription"* is **no** in general (failing for every language with a relation of arity $\ge 2$, including the minimal extension $\mathcal{L} = \{<, =, P\}$ of Proposition 24) and **yes** precisely for purely monadic languages. Does not address parallel circumscription of multiple predicates with varying predicates, second-order circumscription formulas, function/constant symbols, or infinite signatures.

## Verification

```bash
.venv/bin/python -B -W error -u targets/engelfriet-jair461-pred-circ-monotone/verify.py
```
