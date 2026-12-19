---
source: "Pascal Caron, Jean-Gabriel Luque, and Bruno Patrou, 'State complexity of catenation combined with boolean operations', arXiv:1707.03174v1 (11 Jul 2017) / CAI 2017 / Theor. Comput. Sci. 800:15–30 (2019), doi:10.1016/j.tcs.2019.10.013, Section 6 ('Conclusion', arxiv.tex lines 2102–2104) and Theorem at line 1377"
status: reported
owner: c-sc-2
updated: 2026-12-17T09:34:00Z
identifiers:
  - arXiv:1707.03174v1
  - doi:10.1016/j.tcs.2019.10.013
  - state-complexity
  - alphabet-optimality
  - catenation-union
---

# Three Letters Are Strictly Necessary for $A \cdot (B \cup C)$ (General Complete DFAs)

## Verbatim Open Problem (`arXiv:1707.03174v1`, `arxiv.tex` L1377 & L2102–2104)
- Theorem (L1377): *"The state complexity $\mathrm{sc}_{*\cdot (*\cup *)}(m,n,p)$ is $(m-1)2^{n+p}+2^{n+p-2}$. In both cases, the bound is reached by the three-letters witness $W_{m,n,p}^{\star\cdot(\star\circ\star)}$."* *(Note: for $A_m \cdot (B_n \cup C_p)$, $S_B = \emptyset \iff S_C = \emptyset$ holds along every run, so the exact reachable state-set cardinality is $U_\cup(m,n,p) := (m-1)((2^n-1)(2^p-1)+1)+2^{n+p-2}$, e.g. $116$ rather than $144$ at $(3,3,3)$, attained by a 3-letter Brzozowski witness. Theorem 1 rules out $|\Sigma| \le 2$ against $U_\cup(m,n,p)$, and a fortiori against L1377's written expression.)*
- Section 6 Conclusion (L2102–2104): *"In particular, the optimality of the size of the alphabet remains a difficult problem which may require the development of algebraic and combinatorial tools."*

## Resolution Summary
- **Result:** **TRUE (3 letters are strictly necessary for $A \cdot (B \cup C)$ — for ALL $m, n, p \ge 2$ and ALL complete DFAs, with ZERO Brzozowski restriction and ZERO $\gcd$ restriction).**
- **Theorem 1:** For every finite alphabet $\Sigma$ with $|\Sigma| \le 2$, every $m, n, p \ge 2$, and every triple of complete DFAs $(A_m, B_n, C_p)$ over $\Sigma$,
  $$\mathrm{sc}\bigl(L(A_m) \cdot (L(B_n) \cup L(C_p))\bigr) < U_\cup(m, n, p) := (m - 1)\bigl((2^n - 1)(2^p - 1) + 1\bigr) + 2^{n + p - 2}.$$
- **Exclusions:** Does not settle $(A \cup B) \cdot C$ or $(A \oplus B) \cdot C$ (for $A \cdot (B \oplus C)$ Brzozowski witnesses see Report `#452`; for $(A \cap B) \cdot C$ see Report `#458`; for $A \cdot (B \cap C)$ see `caron-1707.03174-abinc-3letters`). Does not claim a proof for all $m, n, p \ge 3$ of exact attainment of $U_\cup(m,n,p)$ beyond citing `1707.03174` / `CGKY11` and verifying small instances in `verify.py`.
