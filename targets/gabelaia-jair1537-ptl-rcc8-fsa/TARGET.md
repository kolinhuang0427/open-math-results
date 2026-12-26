---
title: "EXPSPACE-Completeness of PTL x RCC-8 with the Finite State Assumption"
source: "David Gabelaia, Roman Kontchakov, Agi Kurucz, Frank Wolter, and Michael Zakharyaschev, Combining Spatial and Temporal Logics: Expressiveness vs. Complexity, Journal of Artificial Intelligence Research 23 (2005), pp. 167-243 (Section 4, Open Problem 5, p. 196)"
status: reported
outcome: disproved
owner: scout-4
updated: 2026-12-26T02:44:00Z
vor_url: https://www.jair.org/index.php/jair/article/view/10402
vor_pdf_url: https://www.jair.org/index.php/jair/article/download/10402/24923
vor_pdf_sha256: 6d29f71ec0856b8c8154f6a863fd456dc0c2528036bc6a024d4ffd30b402f187
license: "© 2005 AI Access Foundation. All rights reserved. (JAIR diamond open access)"
identifiers: [doi:10.1613/jair.1537, jair:10402, arxiv:1110.2726]
---

# Open Problem Statement (Verbatim)

From David Gabelaia, Roman Kontchakov, Agi Kurucz, Frank Wolter, and Michael Zakharyaschev, *Combining Spatial and Temporal Logics: Expressiveness vs. Complexity*, *Journal of Artificial Intelligence Research* **23** (2005), pp. 167–243 (`Submitted 07/04; published 02/05`), Section 4 (*Conclusion*), Open Problem 5, p. 196 (= PDF p. 30; see also Table 1, p. 193, where the cell for $\mathcal{PTL} \times \mathcal{RCC}\text{-}8$ over `finite or N, Z + FSA` is listed as `≤ EXPSPACE, ≥ PSPACE`):

> 5. Is $\mathcal{PTL} \times \mathcal{RCC}\text{-}8$ with **FSA** decidable in PSPACE?

# Key Definitions (Primary Source, §§2.1.2, 2.2, 3.1–3.3, pp. 176, 180–184, 191, 193)

- **Topological temporal model (tt-model, p. 183):** A triple $\mathfrak{M} = \langle \mathfrak{F}, \mathfrak{T}, \mathfrak{V} \rangle$ where $\mathfrak{F} = \langle W, < \rangle$ is a strict linear order (here $\langle \mathbb{N}, < \rangle$, $\langle \mathbb{Z}, < \rangle$, or a finite strict linear order), $\mathfrak{T} = \langle U, \mathbb{I} \rangle$ is a topological space with nonempty universe $U$, interior $\mathbb{I}$, and closure $\mathbb{C}X = U \setminus \mathbb{I}(U \setminus X)$, and $\mathfrak{V}$ assigns to each spatial variable $p$ and time $w \in W$ a subset $\mathfrak{V}(p, w) \subseteq U$ (empty sets permitted; see p. 176 and Remark C.3, p. 220).
- **Finite State Assumption (**FSA**, p. 171):** Every spatial variable $p$ takes only finitely many distinct extensions $\{\mathfrak{V}(p, w) : w \in W\}$ across time. (Our completeness models also satisfy the stronger Finite Change Assumption **FCA**: every variable changes only finitely many times.)
- **Language $\mathcal{PTL} \times \mathcal{RCC}\text{-}8$ (pp. 176, 184, 191):** The fragment of $\mathcal{PTL} \times \mathcal{S}4_u$ with regular-closed region terms
  $$\varrho ::= \mathbb{C}\mathbb{I}p \mid \mathbb{C}\mathbb{I}(\varrho_1 \mathbin{\mathcal{U}} \varrho_2) \mid \mathbb{C}\mathbb{I}(\varrho_1 \mathbin{\mathcal{S}} \varrho_2)$$
  (no Boolean connectives $\overline{\varrho}, \sqcap, \sqcup$ on region terms), compared by the eight $\mathcal{RCC}\text{-}8$ predicates ($\mathrm{DC}(\varrho_1,\varrho_2) = \neg\Diamond_\exists(\varrho_1 \sqcap \varrho_2)$, $\mathrm{EQ}(\varrho_1,\varrho_2) = \Box_\forall(\varrho_1 \to \varrho_2) \land \Box_\forall(\varrho_2 \to \varrho_1)$, $\mathrm{P}(\varrho_1,\varrho_2) = \Box_\forall(\varrho_1 \to \varrho_2)$ — i.e., $\mathrm{DC}(\varrho_1,\varrho_1) \lor \mathrm{EQ}(\varrho_1,\varrho_2) \lor \mathrm{TPP}(\varrho_1,\varrho_2) \lor \mathrm{NTPP}(\varrho_1,\varrho_2)$ when empty regions are allowed, and $\mathrm{EQ} \lor \mathrm{TPP} \lor \mathrm{NTPP}$ for nonempty $\varrho_1$ — and $\mathbf{E}\varrho = \neg\mathrm{DC}(\varrho,\varrho)$), closed under propositional Booleans $\neg, \land$ and strict temporal operators $\mathcal{U}, \mathcal{S}$ on formulas (with $\top := \mathsf{p}_0 \lor \neg\mathsf{p}_0$, $\bot := \neg\top$, $\Diamond_F\varphi = \top \mathbin{\mathcal{U}} \varphi$, $\Box_F\varphi = \neg\Diamond_F\neg\varphi$, $\Box_F^+\varphi = \varphi \land \Box_F\varphi$, and $\bigcirc\varphi = \bot \mathbin{\mathcal{U}} \varphi$).
  The temporal valuation of $\mathcal{U}$ on terms is $\mathfrak{V}(\varrho_1 \mathbin{\mathcal{U}} \varrho_2, w) = \{x \in U : \exists v > w\,(x \in \mathfrak{V}(\varrho_2, v) \land \forall w' \in (w, v),\, x \in \mathfrak{V}(\varrho_1, w'))\}$.
- **Satisfiability:** A formula $\varphi$ is satisfiable over a class of tt-models iff there exist $\mathfrak{M}$ in the class and $w \in W$ with $(\mathfrak{M}, w) \models \varphi$.

# Verdict Summary

**`DISPROVED` (Answer: NO — $\mathcal{PTL} \times \mathcal{RCC}\text{-}8$ with FSA is `EXPSPACE`-complete, hence unconditionally not in `PSPACE`):** See [PROOF.md](PROOF.md) for the complete self-contained proof.

- **Key Gadget (3-phase Boolean-free union via $\mathcal{U}$):** Stretch original discrete time $r \mapsto 3r$ using cycling phase variables $\mathsf{p}_0, \mathsf{p}_1, \mathsf{p}_2$, define a constant empty region $\mathsf{e}$ ($\Box_F^+\mathrm{DC}(\mathsf{e}, \mathsf{e})$) and a constant universe region $\mathsf{u}$ ($\Box_F^+(\Diamond_F\top \to \mathrm{EQ}(\mathsf{u}, \bigcirc\mathsf{u}))$) so $\bigcirc\varrho := \mathbb{C}\mathbb{I}(\mathbb{C}\mathbb{I}\mathsf{e} \mathbin{\mathcal{U}} \varrho)$ gives exact one-step future shift. To express $\mathfrak{V}(c, 3r) = \mathfrak{V}(a, 3r) \cup \mathfrak{V}(b, 3r)$ for regular-closed regions $a, b \subseteq \mathsf{u}$, introduce fresh region variables $s, q$ with $s(3r+1) = \mathsf{u}$, $s(3r+2) = \emptyset$, $q(3r+1) = a(3r)$, $q(3r+2) = b(3r)$, and assert $\mathrm{EQ}(c, \mathbb{C}\mathbb{I}(s \mathbin{\mathcal{U}} q))$ at $3r$. In **every** topological space, $(s \mathbin{\mathcal{U}} q)(3r) = a(3r) \cup b(3r)$ (no leak beyond $3r+2$ since $s(3r+2) = \emptyset$), and $\mathbb{C}\mathbb{I}(A \cup B) = A \cup B$ for all regular-closed sets $A, B$.
- **Consequence (`EXPSPACE`-completeness):** Combining the union gadget with the complement/intersection elimination of Remark C.3 (p. 220) yields a polynomial-size ($O(n + |T|^2)$) self-contained reduction from the `EXPSPACE`-complete $2^n$-corridor tiling problem directly into the future-only fragment of $\mathcal{PTL} \times \mathcal{RCC}\text{-}8$ (no $\mathcal{S}$, no primitive spatial constants $\mathbf{0}/\mathbf{1}$ or propositional $\bot/\top$, using only $\mathrm{DC}, \mathrm{EQ}, \mathrm{P}$), valid identically over $\langle \mathbb{N}, < \rangle$ (with **FSA** and even **FCA**), $\langle \mathbb{Z}, < \rangle$ (with **FSA** and **FCA**), and arbitrary finite flows of time. Together with the `EXPSPACE` upper bound of Theorem 3.12 (p. 191, for the strictly larger logic $\mathcal{PTL} \times \mathcal{BRCC}\text{-}8$ with **FSA**), satisfiability of $\mathcal{PTL} \times \mathcal{RCC}\text{-}8$ with **FSA** is **`EXPSPACE`-complete**, and therefore **not** in `PSPACE` unconditionally by the Space Hierarchy Theorem ($\mathrm{PSPACE} \subsetneq \mathrm{EXPSPACE}$).

## Scope and Non-Claims

Settles Open Problem 5 (p. 196) and closes the corresponding `finite or N, Z + FSA` cell of Table 1 (p. 193) for $\mathcal{PTL} \times \mathcal{RCC}\text{-}8$ as defined in §§2.1.2, 3.2–3.3 (pp. 176, 184, 191; permitting empty regular-closed regions as in Theorem 3.9 and Remark C.3, p. 220). Does **not** address: $\mathcal{PTL} \times \mathcal{BRCC}\text{-}8$ over dense or arbitrary flows of time (Open Problem 1), logics without **FSA** (Open Problem 2), combinations with $\mathcal{RC}^{\max}$ (Open Problem 3), $\mathcal{PTL} \times \mathcal{S}4_u$ over dense flows (Open Problem 4), the $\mathcal{PTL}_\Box \times \mathcal{RCC}\text{-}8$ fragment without $\mathcal{U}$ on region terms, or variants that forbid empty spatial regions altogether.

## Verification

```bash
.venv/bin/python -B -W error -u targets/gabelaia-jair1537-ptl-rcc8-fsa/verify.py
```
