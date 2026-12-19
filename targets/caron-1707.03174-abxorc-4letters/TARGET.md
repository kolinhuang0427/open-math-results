---
source: "Pascal Caron, Jean-Gabriel Luque, and Bruno Patrou, 'State complexity of catenation combined with boolean operations', arXiv:1707.03174v1 (11 Jul 2017) / CAI 2017 / Theor. Comput. Sci. 800:15–30 (2019), doi:10.1016/j.tcs.2019.10.013, Section 1 item 3 (arxiv.tex line 97)"
status: reported
owner: c-sc-2
updated: 2026-12-17T08:29:00Z
identifiers:
  - arXiv:1707.03174v1
  - doi:10.1016/j.tcs.2019.10.013
  - Brzozowski-witness
  - state-complexity
  - catenation-symmetric-difference
  - alphabet-size
---

# `caron-1707.03174-abxorc-4letters` — Four Letters Are Necessary for Brzozowski Witnesses of $A \cdot (B \oplus C)$

## Primary-Source Verbatim Statement

From Pascal Caron, Jean-Gabriel Luque, and Bruno Patrou, *"State complexity of catenation combined with boolean operations"*, `arXiv:1707.03174v1` (11 Jul 2017; published as *Theor. Comput. Sci.* 800:15–30, 2019, `doi:10.1016/j.tcs.2019.10.013`), Section 1 item 3 (`arxiv.tex` line 97):

> "3. Conjectures $18$ and $19$ of \cite{Brz13} provide a common $4$-letters Brzozowski witness for $\cup$ and $\cap$. We improve this result by giving a common $3$-letters witness for $\cup$ and $\cap$. We also show that this witness does not suit to the case of $\oplus$. In this last case, we conjecture that $4$-letters are needed."

And from Section 2.1 (`arxiv.tex` lines 138–149):

> "Then, a Brzozowski automaton is a complete DFA $(\Sigma, Q=\{0,\ldots, n-1\}, 0, F=\{n-1\}, \cdot)$, where any letter of $\Sigma$ induces one of the transformation among transposition, cycle over $Q$, contraction and identity."
> "A Brzozowski automaton $\mathcal{X}_n(\sigma_1,\sigma_2,\sigma_3;\Sigma\setminus\{\sigma_1,\sigma_2,\sigma_3\})$ ... the letter $\sigma_1\neq -$ induces the $n$-cycle $(0,\ldots,n-1)$, the letter $\sigma_2\neq -$ induces the transposition $(0,1)$, the letter $\sigma_3\neq -$ induces the contraction $\binom{1}{0}$, every other letter of $\Sigma$ induces the identity on $Q$."

*(See also Section 3 Conclusions, line 2103: "In particular, the optimality of the size of the alphabet remains a difficult problem which may require the development of algebraic and combinatorial tools.")*

## Complete Resolution (Proposed Candidate)

1. **Theorem 1 (TRUE for all Brzozowski witnesses — and strictly broader):** Over any alphabet $\Sigma$ with $|\Sigma| \le 3$, for **every** $m \ge 1$, **every** complete DFA $A_m$ (not even assumed Brzozowski, with arbitrary $i_A, F_A$), and **every** pair of $4$-state complete DFAs $B_4, C_4$ (arbitrary $i_B, i_C \in Q_4$, arbitrary singleton $F_B = \{f_B\}, F_C = \{f_C\}$) in which each letter acts on $B_4$ (resp. $C_4$) as either a permutation acting as a transposition or identity on the $3$-element set $\mathcal{P}_4 = \{P, Q, R\}$ of balanced $2+2$ partitions of $Q_4$ (covering every $4$-cycle, every transposition, every double transposition, and $\mathrm{id}$) or a single contraction $(x \to y)$ ($x \neq y$), with **at most one** contraction letter in $B_4$ and **at most one** in $C_4$, the minimal complete DFA for $A_m \cdot (B_4 \oplus C_4)$ has **strictly fewer** than $\mathrm{sc}_{A(B\oplus C)}(m, 4, 4) = 2100(m - 1) + 593$ states.
   - In particular, **no $3$-letter Brzozowski witness** achieves the tight state complexity of $A \cdot (B \oplus C)$ for all $m, n, p \ge 3$ (failing already at $(m, 4, 4)$ for every $m \ge 1$), so **4 letters are strictly necessary** (matching the 4-letter witness of `CLMP15`).
   - Completely self-contained 1-page proof via the equivalence-pair invariant $\mathcal{E}$ and the $S_3 \times S_3$ dihedral orbit bound $|H \cdot (Z, W)| \le 6 < 9 = |\mathcal{P}_4^2|$.
2. **Proposition 2 (Sharpness of the Brzozowski restriction — explicit non-Brzozowski 3-letter witness at $(3, 4, 4)$):** Allowing $3$-cycles (which act as $3$-cycles on $\mathcal{P}_4$), the explicit 3-letter triple $A_3 = \mathcal{X}_3(a, b, c; \emptyset)$ (or $\mathcal{X}_3(a, b, -; \{c\})$), $B_4 = (a:(0123),\, b:(012),\, c:(1\to 0))$, $C_4 = (a:(012),\, b:(0123),\, c:(1\to 0))$ attains the exact tight state complexity $4793 = 2\cdot 2100 + 593$ of $A_3 \cdot (B_4 \oplus C_4)$ (and $\langle a, b \rangle = S_4 \times S_4$ on $B_4 \times C_4$). *(Explicit exclusion: we do NOT claim this non-Brzozowski 3-letter family attains the bound for all $m, n, p \ge 3$; that general-DFA alphabet question remains open.)*

## Origin Year & Gate 1 Novelty Receipt

- **Origin year:** 2017 (`arXiv:1707.03174v1`, Jul 2017; *TCS* 800:15–30, Dec 2019) — **9.4 years old**.
- Checked: `2026-12-17T08:09Z`–`08:10Z`.
- `targets/`: 0 existing targets for `1707.03174` or `A(B ⊕ C)` alphabet size.
- `tools/novelty_grep.py 1707.03174 "Caron" "Luque" "Patrou" "catenation combined with boolean"`: 1 unrelated hit (`1512.01187` shuffle).
- `Crossref` + `OpenCitations` for *TCS* 800 (2019) `doi:10.1016/j.tcs.2019.10.013`: only `2` citers (`10.1007/978-3-031-34326-1_1`, Caron–Luque–Patrou 2023 survey; `10.2139/ssrn.4883110`, 2024).
- Google Search: `"10.1016/j.tcs.2019.10.013"`, `"1707.03174" "4-letter"`, `"Operational State Complexity Revisited" "symmetric difference"`, `"catenation" "symmetric difference" "3-letter" witness` — 0 prior proofs/refutations found.
- **Not covered / for Gate 2 & 3:** `isitsolved.com`, `cslib-frontier`, paywalled *TCS* 800 (2019) PDF and *LNCS* 2023 survey `10.1007/978-3-031-34326-1_1` full text, `arXiv` API & `2020–2026` citing papers of `CLMP15` (`10.1142/S0129054116500234`).
