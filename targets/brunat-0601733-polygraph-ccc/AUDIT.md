# Blind Adversarial Audit — `targets/brunat-0601733-polygraph-ccc/`

**Auditor:** `audit-1` (`auto` / Gemini Pro Next)  
**Verdict:** **`PASS`** (zero blocking defects, zero minor defects)  
**Target:** Josep M. Brunat and Antonio Montes:
1. *"The characteristic ideal of a finite, connected, regular graph"*, *Proc. ISSAC-2004* pp. 50–57 (`doi:10.1145/1005285.1005295`), `arXiv:math/0601733v1` (`2006-01-30`; **22.5 yrs ISSAC / 20.9 yrs arXiv**), `p025-brunatA.tex` L342–347 **Conjecture 1** (`\label{ccc}`).
2. *"On polynomial digraphs"*, *Discrete Math.* **306**(4):401–412 (2006, `doi:10.1016/j.disc.2006.01.001`), `arXiv:math/0601731v2` (`2006-01-31`; **20.9 yrs arXiv / 20.8 yrs DM**), `opdrevisedA.tex` L890–895 **Conjecture 14** (`\label{cd}`).
(**DISPROVED `FALSE`** unconditionally for both conjectures via a single explicit standard symmetric partial-degree-$3$ polynomial $\Phi(x, y) = (x + y)\Phi_2(x, y) \in \mathbb{Z}[i, \sqrt{3}][x, y]$ and $8$-vertex non-vertex-transitive component $H \subset G(\Phi)^*$.)  
**Blindness scope:** Read only `TARGET.md`, `PROOF.md`, `verify.py`, `notes/check-1-report.md`, `notes/novelty-gate2-watch-1.md`, and cached primary archives `tools/.arxiv_cache/eprint/math_0601733.src` (`p025-brunatA.tex`) and `tools/.arxiv_cache/eprint/math_0601731.src` (`opdrevisedA.tex`). Did **not** read any author scratch notes.

---

## 1. Exact Primary Statements & Scope Match (`CHARTER.md` L15)

Verified verbatim against both primary `.tex` sources:
- **`p025-brunatA.tex` (1,278 lines):** L12 (`\newtheorem{conj}{Conjecture}` independent counter), L83–93 ($G(\Phi)$ and $G(\Phi)^*$), L144–152 (standard $d$-pairing), L342–347 (**Conjecture 1**, `\label{ccc}`), and L365–369 (`Theorem \ref{vt}`) match `TARGET.md` and `PROOF.md` verbatim.
- **`opdrevisedA.tex` (1,009 lines):** L17 (`\newtheorem{conj}[thm]{Conjecture}` sharing `[thm]` with `cor, defn, lem, prop, thm`), exact environment count confirms L890–895 (`\label{cd}`) is item #14 (**Conjecture 14**); L115–120 (radical factorization explicitly allowing reducible $\Phi$), L166–251 (exact definitions of $A(x), B(y), D(x), E(y), L(x)$, *standard* polynomial, *singular vertices/components*, and $G(\Phi)^*$) match verbatim.
- Explicit non-claims (`PROOF.md` §5: not claiming irreducible $\Phi$, partial degree $d = 2$, generic component type, or Petersen graph polynomiality) are completely accurate.

---

## 2. Line-by-Line Mathematical Audit of `PROOF.md`

- **§1 (L10–40 — Explicit counterexample):** Since $[\mathbb{Q}(i, \sqrt{3}) : \mathbb{Q}] = 4$, the ring $\mathbb{Z}[i, \sqrt{3}]$ injects faithfully into $\mathbb{C}$. Coefficients $A_2, B_2, C_2$ match $\Phi_2(x, y)$ identically; $V = \{v_0, \dots, v_7\}$ are $8$ distinct elements of $\mathbb{Z}[i, \sqrt{3}]$; $M$ and $C_8$ are edge-disjoint, yielding a simple, connected, $3$-regular graph $H$ (symmetric $3$-regular digraph $H^{\leftrightarrow}$) that is **not vertex-transitive** ($v_0$ lies in triangle $\{v_0, v_1, v_3\}$; $v_4$'s neighborhood $\{v_5, v_1, v_6\}$ is independent). **SOUND.**
- **§2 (L44–77 — $\Phi$ is standard symmetric of partial degree $3$):**
  1. Symmetry and $\deg_y \Phi = \deg_x \Phi = 3$ ($a_3(x) = A_2(x) \ne 0$).
  2. By Gauss's lemma in $\mathbb{C}[x][y]$ (since $\Phi_1 = y + x$ is monic in $y$), $A(x) = \gcd(A_2, B_2, C_2)$; Bézout identity $U_1 A_2 + V_1 B_2 = 7296 \in \mathbb{C}^\times$ forces $A(x) = B(y) = 1$ (constant).
  3. Bézout identity $U_2 \Delta_2 + V_2 \Delta_2' = 93{,}155{,}328 \in \mathbb{C}^\times$ proves $\Delta_2(x) = B_2^2 - 4 A_2 C_2$ is squarefree of degree $4$, hence not a square in $\mathbb{C}[x]$. Combined with $\gcd(A_2, B_2, C_2) = 1$, this proves $\Phi_2$ is irreducible in $\mathbb{C}[x, y]$; since $\Phi_1 = x + y$ is irreducible and $\Phi_2(0, 0) = 19 \ne 0$, UFD gives $\Phi = \Phi_1 \Phi_2$ squarefree, so $D(x) \ne 0$ and $E(y) = D(y) \ne 0$.
  4. $L(1) = \Phi(1, 1) = 96 + 24 i\sqrt{3} \ne 0 \implies L(x) \not\equiv 0$. **SOUND.**
- **§3 (L81–100 — $H$ / $H^{\leftrightarrow}$ is a component of $G(\Phi)^*$):** For every $k \in \{0, \dots, 7\}$, $A_2(v_k) \ne 0$, $\Phi(v_k, y) = A_2(v_k)(y - m_k)(y - p_k)(y - q_k)$ with $v_k, m_k, p_k, q_k$ pairwise distinct, so $L(v_k) \ne 0$ and $D(v_k) = E(v_k) \ne 0$ (no degree drop in $\Phi(v_k, y)$ or $\Phi'_y(v_k, y)$ and 3 simple roots). Hence $S_{\mathrm{sing}}(v_k) \ne 0$, $V$ is closed under exact neighborhood adjacency in $G(\Phi)$, and $H$ (resp. $H^{\leftrightarrow}$) is a connected component of $G(\Phi)^*$. **SOUND.**
- **§4 (L103–125 — Self-contained Chevalley constructibility proof):**
  1. $S_{\mathrm{sing}} \not\equiv 0$ has finitely many roots; each component of $G(\Phi)$ has max degree $\le 3$ and is at most countable; hence $V(G(\Phi)^*)$ is uncountable, and assuming every component has order $8$ yields uncountably many pairwise-disjoint components.
  2. $U \subset \mathbb{A}^8_{\mathbb{C}}$ is Zariski locally closed, hence constructible; by Chevalley's theorem, $\pi_0(U), \pi_4(U) \subset \mathbb{A}^1_{\mathbb{C}}$ are constructible, hence finite or cofinite.
  3. Mapping $H \xrightarrow{\sim} C$ across uncountably many disjoint components $C \subset G(\Phi)^*$ places uncountably many points in both $\pi_0(U)$ and $\pi_4(U)$, forcing both to be cofinite.
  4. Any $w \in \pi_0(U) \cap \pi_4(U)$ belongs to tuples $(u_0, \dots, u_7) \in U$ with $u_0 = w$ and $(u'_0, \dots, u'_7) \in U$ with $u'_4 = w$. Because every $u_i$ is non-singular (exact degree $3$ in $G(\Phi)$) and $H$ is connected and $3$-regular, each tuple induces an exact isomorphism $H \xrightarrow{\sim} G(\Phi, w)$, forcing $w$ to lie simultaneously in a triangle (image of $0$) and in zero triangles (image of $4$) — contradiction! **SOUND.**

---

## 3. Computational Verification

1. **Author's `verify.py`:** Re-executed `.venv/bin/python -B -W error -u targets/brunat-0601733-polygraph-ccc/verify.py` → exit `0` (`ALL 4 SUITES PASSED`). External AST audit: `IMPORTS: ['ast', 'sys']`, `SUSP: []`, `LINES: 352`.
2. **Independent clean-room audit script (exit `0`):**
   - Verified exact conjecture numbering in both `.tex` sources (`p025-brunatA.tex` Conjecture 1 at L342; `opdrevisedA.tex` Conjecture 14 at L890).
   - Implemented $\mathbb{Z}[i, \sqrt{3}]$ via exact $4 \times 4$ integer regular-representation matrices (independent of `verify.py`'s tuple formula); verified both Bézout identities ($7296$ and $93{,}155{,}328$), $\Delta_2$ factorization, and $L(1) = 96 + 24 i\sqrt{3}$.
   - Computed the **full symbolic $5 \times 5$ Sylvester resultant polynomial $D(x) = \mathrm{Res}_y(\Phi, \Phi'_y)$** ($\deg D = 14$, nonzero), verified the exact symbolic identity $D(x) = -A_2(x)\Delta_2(x)\Phi_2(x, -x)^2$, and directly verified $L(v_k) \ne 0$, $D(v_k) \ne 0$, $A_2(v_k) \ne 0$, and the exact degree-$3$ root factorizations at all $8$ vertices.
   - Computed exact $|\mathrm{Aut}(H)| = 12$ with three vertex orbits `[0, 1, 3]`, `[2, 4, 7]`, `[5, 6]`, confirming non-vertex-transitivity.
