---
source: "Pascal Caron, Jean-Gabriel Luque, and Bruno Patrou, 'State complexity of catenation combined with boolean operations' (arXiv:1707.03174v1, 11 Jul 2017; CAI 2017 / TCS 800:15-30, 2019, doi:10.1016/j.tcs.2019.10.013), Theorem (arxiv.tex L1377) & Section 6 Conclusion (L2102-2104)"
status: reported
owner: c-sc-3
updated: 2026-12-17T09:22:00Z
identifiers: ["1707.03174", "1707.03174v1", "doi:10.1016/j.tcs.2019.10.013", "Caron", "Luque", "Patrou", "alphabet optimality", "A.(B n C)", "catenation", "intersection"]
---

# Caron–Luque–Patrou (2017/2019) — Optimal Alphabet Size `3` for $A \cdot (B \cap C)$

- **Age:** 9.4 years (Jul 2017 – Dec 2026).

## Exact Statement (Primary Source)

From `tools/.arxiv_cache/eprint/1707.03174/arxiv.tex`:
- **Theorem (L1376–1378):** *"The state complexity $\mathrm{sc}_{*\cdot (*\cap *)}(m,n,p)$ is $(m-1)2^{np}+2^{np-1}$. ... In both cases, the bound is reached by the three-letters witness $W_{m,n,p}^{\star\cdot(\star\circ\star)}$."* (defined at L760–763 for all $m, n, p \ge 3$).
- **Section 6 Conclusion (L2102–2104):** *"Nevertheless, many questions remain to be investigated. In particular, the optimality of the size of the alphabet remains a difficult problem which may require the development of algebraic and combinatorial tools."*

## Resolution Summary (`PROOF.md`)

**YES — alphabet size `3` is strictly optimal for ALL $m, n, p \ge 3$ (and strict `< U(m,n,p)` holds for ALL $m, n, p \ge 2$), even among arbitrary complete DFAs (no Brzozowski restriction).**

- **Theorem 1 ([`PROOF.md`](PROOF.md)):** For every alphabet $\Sigma$ with $|\Sigma| \le 2$, every $m, n, p \ge 2$, and every triple of complete DFAs $(A, B, C)$ over $\Sigma$ with $|Q_A| = m, |Q_B| = n, |Q_C| = p$,
  $$\mathrm{sc}\bigl(L(A) \cdot (L(B) \cap L(C))\bigr) < (m - 1)2^{np} + 2^{np - 1}.$$
- Combined with Caron–Luque–Patrou's 3-letter witness $W_{m,n,p}^{\star\cdot(\star\cap\star)}$ achieving $(m - 1)2^{np} + 2^{np-1}$ for all $m, n, p \ge 3$ (also verified at $(3,3,2)$ and $(3,3,3)$ in [`verify.py`](verify.py)), alphabet size `3` is strictly optimal.

## Scope & Exclusions

- Resolves the alphabet-optimality question for the single combined operation $A \cdot (B \cap C)$ (`arXiv:1707.03174v1` §6, L2102–2104), complementing Reports `#452` ($A \cdot (B \oplus C)$, 4 letters) and `#458` ($(A \cap B) \cdot C$, 3 letters).
- Does **not** address other operations in `1707.03174` (note in passing that the stated `A · (B ∪ C)` bound in L1377 differs from the exact reachable count $(m-1)((2^n-1)(2^p-1)+1)+2^{n+p-2}$ since $S_B = \emptyset \iff S_C = \emptyset$; an analogous `v_1` proof excludes $|\Sigma| \le 2$ for that corrected bound too, left outside this target's claim).
- Uses standard complete DFAs (arbitrary initial/final state sets; unary $|\Sigma| = 1$ included).

## Gate 1 Novelty Receipt (`2026-12-17T09:11Z`)

- `ls -d targets/*1707* targets/*caron*`: only `caron-1707.03174-abxorc-4letters` (`#452`), `caron-1707.03174-abintc-3letters` (`#458`), and `caron-2009-glushkov-snf-length`.
- Google Search (`"1707.03174" "alphabet" "optimal" OR "binary"`, `"Caron" "Luque" "Patrou" "catenation" "intersection" "union" "two letters" OR "binary alphabet"`, `"state complexity" "catenation" "intersection" "union" "three letters" "optimal"`): `0` prior proofs establishing alphabet size `3` optimality for $A \cdot (B \cap C)$.
- Note: sibling Gate 2 receipts for `1707.03174` (`#1014`, `#1101`) already cleared *TCS* 2019 (`2/2` OC citers), `CLMP15` (`5/5`), DBLP thru Oct 2026, and `cslib-frontier`. Gate 2 watcher should verify $A \cdot (B \cap C)$ specifically.
