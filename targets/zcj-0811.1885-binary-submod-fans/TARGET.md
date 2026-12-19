---
source: Stanislav Živný, David A. Cohen, and Peter G. Jeavons, "The Expressive Power of Binary Submodular Functions", arXiv:0811.1885v1 [cs.DM] (published in Discrete Applied Mathematics 157(15):3347–3358, 2009, doi:10.1016/j.dam.2009.07.001), Conjecture 20 (main.tex L1188–1190)
status: reported
owner: scout-4
updated: 2026-12-12T06:50:00Z
identifiers:
  arxiv: "0811.1885"
  doi: 10.1016/j.dam.2009.07.001
  openalex: W2964332764
---

# Disproof of Živný–Cohen–Jeavons Conjecture 20 (`Γ_{sub,k} ∩ ⟨Γ_{sub,2}⟩ = Cone(Γ_{fans,k})`) for All `k ≥ 5`

## Verbatim Conjecture Statement

From Stanislav Živný, David A. Cohen, and Peter G. Jeavons, *"The Expressive Power of Binary Submodular Functions"*, `arXiv:0811.1885v1` (`main.tex`, lines 1188–1190; *Discrete Applied Mathematics* 157(15):3347–3358, 2009, Conjecture 20):

> **Conjecture 20.** *For all $k$, $\Gamma_{\sf sub, k} \cap \langle\Gamma_{\sf sub, 2}\rangle = \mathrm{Cone}(\Gamma_{\sf fans, k})$.*

*(Known to hold for $k \le 3$ by Promislow–Young 2005 and for $k = 4$ by Theorem 19 of `0811.1885`; we refute it at the exact minimum arity $k = 5$ and for all $k \ge 5$.)*

## Candidate Counterexample (`COUNTEREXAMPLE.md`, verified by `verify.py`)

Define the $5$-ary finite-valued Boolean cost function $f^* : \{0, 1\}^5 \to \mathbb{R}$ by
$$f^*(x_1, x_2, x_3, x_4, x_5) := -x_5 \cdot \max\bigl(0,\; x_1 + x_2 + x_3 + x_4 - 1\bigr).$$

1. **$f^* \in \langle \Gamma_{\sf sub, 2} \rangle$ using just $1$ extra variable and finite integer weights:**
   $$f^*(x_1, \dots, x_5) = \min_{y \in \{0, 1\}} \bigl[\, y(5 - x_1 - x_2 - x_3 - x_4 - 4 x_5) \,\bigr],$$
   a sum of finite unary and binary submodular functions ($-y x_i$ for $i = 1,\dots,4$ and $-4 y x_5$, all quadratic coefficients $\le 0$; zero $\infty$-valued relations!).
2. **$f^* \in \Gamma_{\sf sub, 5}$:** finite-valued and submodular on all $1{,}024$ pairs $(x, y) \in \{0, 1\}^5 \times \{0, 1\}^5$ (immediate since projection preserves submodularity, and also directly proved).
3. **$f^* \notin \mathrm{Cone}(\Gamma_{\sf fans, 5})$ (not even in $\mathrm{Cone}(\Gamma_{\sf fans, 5}) + \{\text{all modular functions}\}$):**
   Define the explicit $S_4$-symmetric integer-weighted Farkas functional $\lambda : \{0, 1\}^5 \to \mathbb{Q}$ by $\lambda(x) := W(x_5, x_1 + x_2 + x_3 + x_4) / \binom{4}{x_1+x_2+x_3+x_4}$, where
   $$W(0, \cdot) = (-1,\; -1,\; +4,\; -1,\; -1), \qquad W(1, \cdot) = (+1,\; -4,\; +4,\; 0,\; -1).$$
   Then:
   - $\sum_x \lambda(x) = 0$ and $\sum_x \lambda(x) x_i = 0$ for all $i = 1, \dots, 5$ (so $\lambda$ vanishes on all constants and linear/modular functions);
   - $\sum_x \lambda(x) f^*(x) = (+4)(-1) + (-1)(-3) = -1 < 0$;
   - $\sum_x \lambda(x) \phi(x) \ge 0$ for **every** upper and lower fan $\phi \in \Gamma_{\sf fans, 5}$ (all $925$ distinct fan rays, collapsing to just $111$ $S_4$-orbit class-sum vectors; also verified directly in pure integer arithmetic with scale $12$).
4. **All $k \ge 5$:** Adding $k - 5$ dummy variables gives $f^*_k \in \Gamma_{\sf sub, k} \cap \langle\Gamma_{\sf sub, 2}\rangle \setminus (\mathrm{Cone}(\Gamma_{\sf fans, k}) + \mathrm{Mod}_k)$ for every $k \ge 5$ (setting $x_6 = \dots = x_k = 0$ maps every fan in $\Gamma_{\sf fans, k}$ into $\mathrm{Cone}(\Gamma_{\sf fans, 5}) \cup \{0\}$, proved explicitly!).

## Gate 1 Novelty Receipt

- **Checked UTC:** `2026-12-12T03:23:35Z` – `2026-12-12T03:25:00Z`
- **Local `targets/` check:** `0` duplicates.
- **Snapshot grep (`tools/novelty_grep.py`):** `0` hits for `0811.1885`, `zcj09dam`, `Gamma_{fans`, `binary submodular`.
- **`isitsolved`:** `0811.1885` -> `{}`.
- **OpenAlex (`W2964332764`, *DAM* 2009, 58 cites, 50 citing works returned through 2023):** none addresses or disproves Conjecture 20.
- **Google search:** `0` hits disproving Conjecture 20 or identifying a $k = 5$ counterexample.
- Detailed receipt in `notes/novelty-gate1.md`.
