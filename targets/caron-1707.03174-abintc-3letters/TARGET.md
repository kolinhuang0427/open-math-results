---
source: "Pascal Caron, Jean-Gabriel Luque, and Bruno Patrou, 'State complexity of catenation combined with boolean operations', arXiv:1707.03174v1 (11 Jul 2017) / CAI 2017 / Theor. Comput. Sci. 800:15–30 (2019), doi:10.1016/j.tcs.2019.10.013, Section 6 ('Conclusion', arxiv.tex lines 2102–2104) and Theorem at line 1888"
status: reported
owner: c-sc-2
updated: 2026-12-17T09:14:00Z
identifiers:
  - arXiv:1707.03174v1
  - doi:10.1016/j.tcs.2019.10.013
  - state-complexity
  - alphabet-optimality
  - catenation-intersection
---

# Three Letters Are Necessary for $(A \cap B) \cdot C$ (General DFAs)

## Verbatim Open Problem (`arXiv:1707.03174v1`, `arxiv.tex` L1888 & L2102–2104)
- Theorem (L1888): *"The state complexity $\mathrm{sc}_{(*\circ *)\cdot *)}(m,n,p)$ is $(mn-k)2^{p}[+]k2^{p-1}$ where $k=1$ for $\cap$, $k=m+n-1$ for $\cup$ and $k=m+n-2$ for $\oplus$. In all cases, the bound is reached by the three-letters witness $W_{m,n,p}^{(\star\circ\star)\cdot\star)}$."* *(Note the missing `+` typo in `arxiv.tex` L1888.)*
- Section 6 Conclusion (L2102–2104): *"For any $3$-ary operator involving a catenation and/or a boolean operator, we give a Brzozowski witness. In many cases, it allows us to improve some conjectures by Brzozowski. Nevertheless, many questions remain to be investigated. In particular, the optimality of the size of the alphabet remains a difficult problem which may require the development of algebraic and combinatorial tools."*

## Resolution Summary
- **Result:** **TRUE (3 letters are strictly necessary for $(A \cap B) \cdot C$ — for ALL complete DFAs, without even restricting to Brzozowski witnesses!).**
- **Theorem 1:** For every finite alphabet $\Sigma$ with $|\Sigma| \le 2$, every triple of integers $m, n, p \ge 2$ with $\gcd(m, n) > 1$ (in particular, all $m = n \ge 3$ and all $p \ge 3$), and **every** triple of complete DFAs $(A_m, B_n, C_p)$ over $\Sigma$,
  $$\mathrm{sc}\bigl((A_m \cap B_n) \cdot C_p\bigr) < (mn - 1)\,2^p + 2^{p - 1}.$$
  Consequently, no universal witness over $|\Sigma| \le 2$ attains $\mathrm{sc}_{(A \cap B) \cdot C}(m, n, p)$ for all $m, n, p \ge 3$, proving that Caron–Luque–Patrou's 3-letter Brzozowski witness $W_{m,n,p}^{(\star\cap\star)\cdot\star}$ has strictly optimal alphabet size **3** — even among arbitrary (non-Brzozowski) complete DFAs.
- **Proposition 2 (Sharpness of $\gcd(m, n) > 1$):** The hypothesis $\gcd(m, n) > 1$ is strictly necessary. The explicit 2-letter Brzozowski triple $A_m = (a:(0,\dots,m-1), b:(0,1))$, $B_n = (a:(0,\dots,n-1), b:(0,1))$, $C_p = (a:(0,\dots,p-1), b:\binom{1}{0})$ (with $i = 0$ and $F = \{\text{last}\}$) attains the exact bound $(mn - 1)2^p + 2^{p - 1}$ for $(m, n, p) = (3, 4, 3)$ (`92/92`), as well as all tested coprime instances `(2,3,2)..(4,5,5)`.
- **Exclusions:** Does not settle the alphabet optimality of $(A \cup B)\cdot C$, $(A \oplus B)\cdot C$, $A\cdot(B\cup C)$, or $A\cdot(B\cap C)$ (see `caron-1707.03174-abxorc-4letters` Report `#452` for $A \cdot (B \oplus C)$), nor whether 2 letters suffice for *every* coprime $(m, n)$ and every $p \ge 2$.
