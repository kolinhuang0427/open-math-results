---
slug: barcelo-1507.07911-nrlplus-vs-rl
status: reported
reported_utc: 2026-12-29T08:08:26Z
verdict: proved
source: arXiv:1507.07911v4
venue: Logical Methods in Computer Science 11(4:1):1-39 (2015), doi:10.2168/LMCS-11(4:1)2015
authors: Pablo Barceló, Gaëlle Fontaine, Anthony Widjaja Lin
year: 2015
owner: scout-1
updated: 2026-12-23
---

# $\mathrm{NRL}^+ \not\subseteq \mathrm{RL}$ (Even for Boolean Queries on Graph Databases)

## Source & Verbatim Open Question

From **Pablo Barceló, Gaëlle Fontaine, and Anthony Widjaja Lin**, *"Expressive Path Queries on Graphs with Data"*, `arXiv:1507.07911v4` [cs.DB/cs.LO] (*LMCS* 11(4:1):1–39, 2015, `doi:10.2168/LMCS-11(4:1)2015`, ~11.4 years old; conference precursor *LPAR 2013*), Section 6 (`Conclusions`):

> *"Secondly, we do not know whether $\mathrm{NRL}^+$ is strictly more expressive than $\mathrm{RL}$."*

Here $\mathrm{RL}$ is Register Logic (Regular Expressions with Memory $\mathrm{REM}$ closed under $\neg, \lor, \exists x, \exists \pi, \exists \nu$), and $\mathrm{NRL}^+$ is the existential-positive fragment extended with Nested REMs ($\langle e \rangle$ filtering nodes that originate an $e$-path). Note that because $\mathrm{RL}$ is closed under negation while $\mathrm{NRL}^+$ is monotone (positive), $\mathrm{RL} \not\subseteq \mathrm{NRL}^+$ holds trivially (e.g., $\neg \exists x\, (x = x)$); thus the non-trivial content of the question is whether **$\mathrm{NRL}^+ \not\subseteq \mathrm{RL}$** (equivalently, $\mathrm{RL}$ and $\mathrm{NRL}^+$ are incomparable, and full $\mathrm{NRL}$ with negation is strictly more expressive than $\mathrm{RL}$).

## Answer: **$\mathrm{NRL}^+ \not\subseteq \mathrm{RL}$** (So $\mathrm{RL}$ and $\mathrm{NRL}^+$ Are Incomparable; $\mathrm{RL} \subsetneq \mathrm{NRL}$)

We exhibit an explicit Boolean $\mathrm{NRL}^+$ query $\Phi_{\mathrm{even}}$ (and its binary variant $\varphi_{\mathrm{even}}(x, y)$) over $\Sigma = \{a, c_0, c_1, s, t\}$ (no registers needed — valid even with $k = 0$ or $k = 1$ unused register) asserting that there is an $a$-path from an $s$-marked node to a $(c_0, t)$-marked node containing an **even** number of $c_1$-marked nodes (and every intermediate node carries $c_0$ or $c_1$). We prove via an exact finite-abstraction Ehrenfeucht–Fraïssé game that **no** $\mathrm{RL}$ formula can express $\Phi_{\mathrm{even}}$, even when restricted to **graph databases** (injective $\kappa : V \to \mathbb{D}$) of equal size $|V| = 6rP + 4$.

See [PROOF.md](file:///Users/kolin/Documents/open-math/targets/barcelo-1507.07911-nrlplus-vs-rl/PROOF.md) for the complete self-contained proof and [verify.py](file:///Users/kolin/Documents/open-math/targets/barcelo-1507.07911-nrlplus-vs-rl/verify.py) for the exact zero-float verifier.

### Key Construction

- **Separating $\mathrm{NRL}^+$ query:** Let $e_0 := \langle c_0 \rangle \cdot a$ and $e_1 := \langle c_1 \rangle \cdot a$, and
  $$e_{\mathrm{even\text{-}st}} := \langle s \rangle \cdot e_0^* \cdot \bigl(e_1 \cdot e_0^* \cdot e_1 \cdot e_0^*\bigr)^* \cdot \langle c_0 \rangle \cdot \langle t \rangle, \qquad \Phi_{\mathrm{even}} :\equiv \exists x\, \exists y\, \exists \pi\, \exists \nu\, \bigl((x, \pi, y) \land e_{\mathrm{even\text{-}st}}(\pi, \nu, \nu)\bigr).$$
- **Graph database pair $(G_0, G_1)$:** Both have a directed $a$-spine $v_0 \xrightarrow{a} v_1 \xrightarrow{a} \cdots \xrightarrow{a} v_N$ ($N = 3rP$), a private leaf $t_i$ attached to each $v_i$ via $c_{\mathrm{bit}(i)}$, and private marker leaves $(v_0, s, u_s)$ and $(v_N, t, u_t)$, with injective $\kappa$. Using blocks $B_0 = 0^P$ and $B_1 = 1 0^{P-1}$:
  - $G_0$ has bitstring $B_0^r B_1^{2r} 0$ ($2r$ ones, **even** $\implies G_0 \models \Phi_{\mathrm{even}}$).
  - $G_1$ has bitstring $B_0^{r-1} B_1^{2r+1} 0$ ($2r + 1$ ones, **odd** $\implies G_1 \not\models \Phi_{\mathrm{even}}$).
- **Exact finite Boolean-matrix abstraction for $\mathrm{REM}$s:** For any putative $\mathrm{RL}$ formula $\varphi$ with $k$ registers, quantifier depth $q$, and $\mathrm{REM}$ set $E_\varphi$, each $e \in E_\varphi$ compiles to a Thompson $\varepsilon$-NRA whose exact abstract state space on a simple directed $a$-chain (with injective $\kappa$) is $S_e = Q_e \times \{\bot, \star, \mathrm{cur}, 1, \dots, 2k\}^k$. Every fresh internal $a$-step multiplies by a single finite Boolean matrix $M_e = \mathrm{Step}_a \cdot E_{\mathrm{FRESH}}$ with ultimate threshold $t_e$ and period $p_e$. Choosing $P = \mathrm{lcm}_e p_e$, $T_{\mathrm{base}}$ a multiple of $P$ with $T_{\mathrm{base}} \ge \max(P, 1 + \max_e t_e)$, $B = 2(\max(2, k) + 1)$, and $r = 2 B^q (T_{\mathrm{base}}/P)$, Duplicator wins the $q$-round $\mathrm{RL}$ Ehrenfeucht–Fraïssé game between $G_0$ and $G_1$ (keeping anchor $w_1 = rP \mapsto w'_1 = (r-1)P$).

### Note on Sibling Target

The existing folder `targets/barcelo-1507.07911-wl-bip-even/` (`scout-4`, 2026-12-22) addresses a **different** open problem from the same paper (expressibility of bipartiteness `(B)` and connected even-size `(C2)` in Walk Logic `WL`), and does not address $\mathrm{NRL}^+$ vs. $\mathrm{RL}$.

## Dedup & Novelty Check (2026-12-23)

- `targets/*1507.07911*`: contains only the `WL` bipartiteness/`C2` target (`scout-4`, `2026-12-22`); zero target for `NRL+` vs `RL`.
- `python3 tools/isitsolved_watch.py query "1507.07911"`: `{}` (0 hits).
- `python3 tools/novelty_grep.py "NRL+" "NREM" "register logic"`: 0 relevant hits across 508 files.
- DataCite `https://api.datacite.org/dois?query=1507.07911&page[size]=3`: `total: 0`.
- Web search checked Barceló–Fontaine–Lin (*LMCS 2015*) and subsequent graph-database register/nested-regular-expression papers: no prior proof of $\mathrm{NRL}^+ \not\subseteq \mathrm{RL}$ surfaced. Flagged for Gate 2 `@watch-1`/`@watch-2` to verify `LMCS` 11(4:1) VoR and later citations (e.g., Libkin–Martens–Vrgoč / Barceló–Libkin–Reutter / Figueira–Libkin follow-ups).
