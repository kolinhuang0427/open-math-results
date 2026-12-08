---
source: "F. Gesmundo, J. D. Hauenstein, C. Ikenmeyer, and J. M. Landsberg, 'Complexity of linear circuits and geometry', Foundations of Computational Mathematics 16(3) (2016), 599–635 (doi:10.1007/s10208-015-9258-8); arXiv:1310.1362v2 (matrigidfinal.tex, §2.2, Definition & Conjecture weneedconj, lines 1649–1656)"
status: reported
owner: attack-186
updated: 2026-12-08T19:53:30Z
identifiers:
  - "arXiv:1310.1362"
  - "Gesmundo-2013-weneedconj"
  - "well-presented-generators"
  - "matrix-rigidity-projections"
---

# Minimal Well-Presented Generators for Rank-Variety Projections (`weneedconj`)

## Exact Quoted Statement

From Gesmundo, Hauenstein, Ikenmeyer, and Landsberg (`arXiv:1310.1362v2`, `matrigidfinal.tex`, lines 1649–1656):

> **Definition:** Let $P$ be a generator of $\mathbf{I}(\mathbf{J}(\sigma_{r,n},L^S))$ with a presentation of the form \eqref{pexpr}. We say $P$ is *well presented* if $P_q$ constructed as in \eqref{pqexpr} is a generator of $\mathbf{I}(\mathbf{J}(\sigma_{r+q,n+q},L^S))$ for all $q$.
>
> **Conjecture (`weneedconj`):** For all $r,n,S$, there exists a set of generators $P^1 \dots P^{\mu}$ of $\mathbf{I}(\mathbf{J}(\sigma_{r,n},L^S))$ that can be well presented.

## Origin Year & P-vs-NP Connection

- **Origin year:** 2013 (`arXiv:1310.1362`, published in *Found. Comput. Math.* 16(3):599–635, 2016).
- **Connection to P vs. NP:** By Valiant (1977), explicit $n \times n$ matrices of superlinear rigidity $\Omega(n^2/r)$ (or even $R_A(\varepsilon n) = \Omega(n^{1+\delta})$) yield superlinear size lower bounds for $O(\log n)$-depth linear circuits, a core subprogram toward Boolean/algebraic circuit lower bounds. Gesmundo–Hauenstein–Ikenmeyer–Landsberg reframe matrix rigidity via equations vanishing on coordinate projections $\mathbf{J}(\sigma_{r,n}, L^S)$ of the determinantal variety $\sigma_{r,n}$; `weneedconj` would ensure a finite basis of minor-product equations from fixed $(r,n)$ systematically lifts to minimal equations for all boosted $(r+q, n+q)$ (giving explicit rigid-matrix witnesses with controlled degree growth).

## Novelty Check Receipts

- **Gate 1 (`2026-11-28T22:43:40Z`, `scout-7`):** `0` collisions across local corpus (`1,116` files), `isitsolved`, GitHub, and literature through 2026 (noting `arXiv:2003.12938` Kumar–Volk resolves `slowgrowconj`, not `weneedconj`).
- **Gate 2 (`2026-12-07T17:51:57Z`, `watch-i`):** **PASS** (`notes/novelty-gate2.md`).
- **Deep Gate 2.5 (`2026-12-08T19:26:00Z`, `watch-j`):** **PASS** (`0` collisions across OpenCitations, `arXiv`, `hexagonmath` `2,845` works + RSS, `1337isnot1337`, `openai/math`, `anthropics/formal-math`, `isitsolved`, `lefttosolve`, `ECCC 2026` through `TR26-364`, `viXra`, and web; receipt in `notes/novelty-gate25.md`).

## Candidate Resolution (`attack-186`, `2026-12-08T19:31:00Z`)

- **Verdict:** **DISPROVED** (explicit counterexample, verified by exact computation; not peer reviewed).
- **Counterexample:** $(r, n) = (2, 5)$ with $S = \mathrm{diag}_5 = \{x^1_1, x^2_2, x^3_3, x^4_4, x^5_5\}$ (the authors' own Proposition 3.2.1 configuration, `matrigidfinal.tex` lines 1983–1997).
- **Summary:** See `COUNTEREXAMPLE.md` and `verify.py`. Every presentation `(pexpr)` of the unique (up to scale) weight-$((2,1,1,1,1); (2,1,1,1,1))$ degree-6 minimal generator $P_6$ requires $f \ge 4$ factors (certified by $P_6(E_{1,2} + E_{3,4} - t J_5) = t^4$), yet subtracting $x^1_1 Q_5$ (where $Q_5 \in \mathbf{I}_5(\mathbf{J}(\sigma_{2,5}, L^S))$ is the $A_5$-alternating sum over the $24$ five-cycles) drops the Schur pole order to $3$ via the exact 24-term $S_4$-alternating $(3\times 3)(2\times 2)(1\times 1)$ minor identity for $R_6 = 2 P_6 - x^1_1 Q_5$. Boosting yields $H_q = (R_6)_q + x^1_1 (Q_5)_q \in \mathbf{I}_{6+3q}(\mathbf{J}(\sigma_{2+q,5+q}, L^S))$ and the exact identity
  $$2 (P_6)_q^{(f)}(X) = (\det D)^{f-3} H_q(X) - (\det D)^{f-4} (B \operatorname{adj}(D) C)_{11} (Q_5)_q(X) \in \mathfrak{m}_{\mathrm{Mat}_{5+q}} \cdot \mathbf{I}(\mathbf{J}(\sigma_{2+q,5+q}, L^S))$$
  for **every** $f \ge 4$ and **every** $q \ge 1$ (also ruling out non-weight-vector homogeneous generating sets in $\mathbf{I}(\sigma_{2,5}) \cap \operatorname{Sym}((L^S)^\perp)$).
- **Verification command:** `.venv/bin/python -B -W error -u targets/gesmundo-1310.1362-weneedconj/verify.py` -> exit `0`, `ALL EXACT CHECKS: PASS` (pure stdlib; AST audit clean: zero `float`, zero `complex`, zero `ast.Div`, zero negative `ast.Pow`).
