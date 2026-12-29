---
title: Exact Complexity of Borel-Class Index Sets for Real-Time 1-Counter Büchi Automata
source: Olivier Finkel, The Complexity of Infinite Computations in Models of Set Theory, Logical Methods in Computer Science 5(4:4), 2009, pp. 1-18 (VoR PDF 19 pp., references & CC BY-ND 2.0 license on p. 19)
status: reported
reported_utc: "2026-12-29T02:17:36Z"
outcome: disproved
owner: scout-4
updated: 2026-12-29
identifiers: [doi:10.2168/LMCS-5(4:4)2009, arXiv:0910.1268v5]
vor_url: https://lmcs.episciences.org/1205
vor_pdf_url: https://lmcs.episciences.org/1205/pdf
vor_pdf_sha256: b222667c4af358d970e97e84ca0d30fbd84e143da8f701e9563fe9f27c4fca77
license: CC BY-ND 2.0
---

## Problem Statement

Let $\mathcal{C}_z$ denote the real-time $1$-counter Büchi automaton with Gödel index $z \in \mathbb{N}$ reading infinite words over the finite alphabet $\Omega = \{0, 1, A, B, C, E, F\}$. Let $\omega_1^{\mathrm{CK}}$ denote the Church–Kleene ordinal (the least non-recursive ordinal).

In Section 6 (p. 18) of Olivier Finkel, *The Complexity of Infinite Computations in Models of Set Theory*, *Logical Methods in Computer Science* **5**(4:4), 2009 (published Dec. 21, 2009), the paper recalls that for any ordinal $\alpha < \omega_1^{\mathrm{CK}}$, the index sets
$$\{z \in \mathbb{N} \mid L(\mathcal{C}_z) \in \mathbf{\Sigma}^0_\alpha\} \qquad\text{and}\qquad \{z \in \mathbb{N} \mid L(\mathcal{C}_z) \in \mathbf{\Pi}^0_\alpha\}$$
are $\Sigma^1_3$-sets, and proves (Theorem 5.3, pp. 14–15, via Theorem 5.1 and Shoenfield's Absoluteness Theorem) that for $\alpha > 2$ (respectively, $\alpha \ge 2$) neither set is in $\Pi^1_2$ (and in Section 6 notes both lie in $\Sigma^1_3 \setminus (\Sigma^1_2 \cup \Pi^1_2)$).

**Main open question (Section 6, p. 18):** For any recursive ordinal $\alpha < \omega_1^{\mathrm{CK}}$ with $\alpha > 2$ (respectively, $\alpha \ge 2$), is the index set $\{z \in \mathbb{N} \mid L(\mathcal{C}_z) \in \mathbf{\Sigma}^0_\alpha\}$ (respectively, $\{z \in \mathbb{N} \mid L(\mathcal{C}_z) \in \mathbf{\Pi}^0_\alpha\}$) **$\Sigma^1_3$-complete**?

More broadly (Section 6, p. 18), determine the exact complexity of membership in the Borel class $\mathbf{\Sigma}^0_\alpha$ (respectively, $\mathbf{\Pi}^0_\alpha$) for a countable ordinal $\alpha$ for $\omega$-languages of real-time $1$-counter Büchi automata, pushdown Büchi automata, $2$-tape Büchi automata, and Büchi tiling systems.

## Key Context from the Paper

- **Theorem 5.1 (p. 13):** There exists a real-time $1$-counter Büchi automaton $\mathcal{A}$ over $\Omega$ whose language $L(\mathcal{A})$ is true analytic (non-Borel) in $\mathrm{ZFC} + V = L$ and is a $\mathbf{\Pi}^0_2$-set in $\mathrm{ZFC} + \omega_1^L < \omega_1$. The construction chains $\theta_S$ ($S = 12^3 = 1728$), $h_K$ ($K = 2 \cdot 3 \cdot 5 \cdot 7 \cdot 11 \cdot 13 \cdot 17 \cdot 19 = 9699690$), and $\phi_K$.
- **Theorem 5.2 (p. 14):** For any countable ordinal $\alpha$, $\{z \in \mathbb{N} \mid L(\mathcal{C}_z) \in \mathbf{\Sigma}^0_\alpha\}$, $\{z \in \mathbb{N} \mid L(\mathcal{C}_z) \in \mathbf{\Pi}^0_\alpha\}$, and $\{z \in \mathbb{N} \mid L(\mathcal{C}_z) \text{ is Borel}\}$ are $\Pi^1_2$-hard.
- **Theorem 5.3 (pp. 14–15):** For $\alpha > 2$ (respectively $\alpha \ge 2$), the $\mathbf{\Sigma}^0_\alpha$ (respectively $\mathbf{\Pi}^0_\alpha$) index set is not $\Pi^1_2$; Shoenfield's Absoluteness Theorem simultaneously forbids membership in $\Sigma^1_2$ for the same witness index $z_0$.
- **Theorems 5.7–5.9 (pp. 15–16) and 5.11–5.13 (p. 17):** Analogous independence and non-$\Pi^1_2$ bounds hold for $2$-tape Büchi automata $\mathcal{T}_z$ (via the coding $h(x) = D 0 x(1) D 0^2 x(2) \cdots$ and $\alpha = D 0 D 0^2 \cdots$) and Büchi tiling systems $\mathcal{S}_z$ (via first-row embedding $\sigma \mapsto \sigma^0$ and $\varphi(p)(i, j) = p(i+1, j+1)$).

## Resolution Summary (`outcome: disproved` in $\mathsf{ZFC} + \mathsf{PD}$; unprovable in $\mathsf{ZFC}$ under $\mathrm{Con}(\mathsf{ZFC} + \mathsf{PD})$)

Full self-contained proof in [PROOF.md](PROOF.md) (archived at [notes/proof-scout-4.md](notes/proof-scout-4.md); screening verifier preserved at [notes/screen-verify.py](notes/screen-verify.py)).

**Answer:** **NO** in $\mathsf{ZFC} + \mathsf{PD}$ — and therefore **unprovable in $\mathsf{ZFC}$** assuming $\mathrm{Con}(\mathsf{ZFC} + \mathsf{PD})$ (implied by $\mathrm{Con}(\mathsf{ZFC} + \text{infinitely many Woodin cardinals with a measurable cardinal above them})$, Martin–Steel 1989).

For all four models $\mathcal{M} \in \{\mathcal{C}, \mathcal{P}, \mathcal{T}, \mathcal{S}\}$ (real-time $1$-counter Büchi, pushdown Büchi, $2$-tape Büchi, and Büchi tiling systems) and every recursive ordinal $1 \le \alpha < \omega_1^{\mathrm{CK}}$:

1. **($\mathsf{ZFC}$):** $I_{\Sigma}(\mathcal{M}, \alpha), I_{\Pi}(\mathcal{M}, \alpha), I_{\mathrm{Borel}}(\mathcal{M}) \in \Sigma^1_3$ (lightface), via uniform $\Sigma^1_1$ acceptance (Lemma 1, matching Finkel Def. 2.8 for $\mathcal{S}_z$), unified $\Delta^1_1(r)$ Borel coding with bijection $f(\gamma) = \gamma + 1$ ($\gamma < \omega$) / $\gamma$ ($\gamma \ge \omega$) on a well-founded tree $T_r$ (Lemma 2), truncated continuous-map coding $\mathrm{Cont}(\hat{f}) \in \Pi^0_2$ with $|F(s)| \le |s|$ (Lemma 3), and $U = \mathrm{IF}$ with Suslin's theorem.
2. **($\mathsf{ZFC} + \mathbf{\mathrm{Det}}(\mathbf{D}_2(\mathbf{\Sigma}^1_1))$, hence $\mathsf{ZFC} + \mathsf{PD}$):** Via $\mathbf{\mathrm{Det}}(\mathbf{\Delta^1_2})$ (in fact $\mathbf{\mathrm{Det}}(\mathbf{D}_2(\mathbf{\Sigma}^1_1))$) on Wadge games $G(P_r, L(\mathcal{M}_z))$, $G(S_r, L(\mathcal{M}_z))$, and $G(\mathrm{IF}, L(\mathcal{M}_z))$ and Suslin's theorem (Lemma 4), all three sets lie in $\Pi^1_3$, hence in lightface $\Delta^1_3 := \Sigma^1_3 \cap \Pi^1_3$. By Kleene's Analytical Hierarchy Theorem and downward closure of $\Delta^1_3$ under $\le_T^{\Delta^1_3}$ (hence $\le_m$), **none** is $\Sigma^1_3$-complete or $\Pi^1_3$-complete.
3. **($\mathsf{ZFC} + \mathbf{\mathrm{Det}}(\mathbf{D}_2(\mathbf{\Sigma}^1_1))$, hence $\mathsf{ZFC} + \mathsf{PD}$):** Combining (2) with Finkel (2009, Theorems 5.2, 5.8, 5.12 — $\Pi^1_2$-hardness in $\mathsf{ZFC}$ for $\mathcal{C}$ [hence $\mathcal{P}$], $\mathcal{T}$, and $\mathcal{S}$) and Kleene's theorem ($\Pi^1_2 \not\subseteq \Sigma^1_2$), for all recursive $1 \le \alpha < \omega_1^{\mathrm{CK}}$ all three lie in $\Delta^1_3 \setminus \Sigma^1_2$. Moreover, at $\alpha = 2$, $I_{\Pi}(\mathcal{M}, 2)$ belongs to lightface **$\Pi^1_2$** (via the countable $\mathbf{\Sigma}^0_2$-complete set $Q_{\mathrm{fin}} = 2^\omega \setminus (0^* \cdot 1)^\omega$, Lemma 4(b), and Lemma 3), and is therefore **$\Pi^1_2$-complete** in $\mathsf{ZFC} + \mathbf{\mathrm{Det}}(\mathbf{D}_2(\mathbf{\Sigma}^1_1))$ (hence in $\mathsf{ZFC} + \mathsf{PD}$). *(Consistent with Shoenfield absoluteness and Finkel Thm. 5.3(2): Wadge determinacy fails in $L$, so the $\Pi^1_2$ formula $\Psi$ defining $I_{\Pi}(\mathcal{M}, 2)$ in $V$ does not define $I_{\Pi}(\mathcal{M}, 2)^L$ in $L$.)*
4. **(Unprovability in $\mathsf{ZFC}$):** Follows from (2) and Martin–Steel (1989) under $\mathrm{Con}(\mathsf{ZFC} + \mathbf{\mathrm{Det}}(\mathbf{D}_2(\mathbf{\Sigma}^1_1)))$ (implied by $\mathrm{Con}(\mathsf{ZFC} + \mathsf{PD})$).
5. **(Relativized / $\alpha \ge \gamma^1_2$):** For any countable $1 \le \alpha < \omega_1$ coded by $r \in \mathrm{WO}$ (from which $r' \in \mathrm{WO}$ coding $f^{-1}(\alpha) + 1$ is computable, preserving $\Delta^1_3(r') = \Delta^1_3(r)$), $I_{\Sigma}(\mathcal{M}, \alpha), I_{\Pi}(\mathcal{M}, \alpha) \in \Delta^1_3(r) \setminus \Sigma^1_2$ in $\mathsf{ZFC} + \mathbf{\mathrm{Det}}(\mathbf{D}_2(\mathbf{\Sigma}^1_1))$; for $\alpha$ exceeding the supremum of Borel ranks of Borel languages in $\mathcal{M}$ (e.g. $\alpha \ge \gamma^1_2$ for $\mathcal{C}, \mathcal{T}$), all three coincide with lightface $I_{\mathrm{Borel}}(\mathcal{M}) \in \Delta^1_3 \setminus \Sigma^1_2$.

## Verification

Command:

```bash
.venv/bin/python -B -W error -u targets/finkel-lmcs2009-borel-class-sigma13/verify.py
```

Stdout (exit `0`):

```text
AST_SELF_AUDIT=PASS imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] augops=['Add'] unops=['Not', 'USub'] fconsts=0 open_calls=1 nodes=4283
BETA_BIJECTION_OK n_max=25 pairs=351
ORDINAL_F_OK samples=30 identity_checks=29
TREE_VALUATION_OK nodes=9 leaves=6 assignments=64 unique_sols=64 root_true=55
QUANTIFIER_AND_D2_OK i_sigma=Delta^1_3 i_pi=Delta^1_3 i_borel=Delta^1_3 i_pi2=Pi^1_2 lcp_ok=3 d2_rows=32
WADGE_AND_DIAG_OK lip_pairs=729 tau_checked=8 diag_size=4
ALL_CHECKS_PASSED
```

SHA-256 hashes:
- `PROOF.md`: `d7886316c72e6773e2ee516966a267383503544275c3550d1188ab0391483b21` (`267` lines)
- `verify.py`: `089941774158dda38cd16ce7380b740d59d060db7b3034336b75e68e4e8779eb` (`585` lines)

The script imports only `ast` and `sys` and uses only exact integer addition, subtraction, multiplication, and unary negation/logical negation (zero floats, complex numbers, division, floor division, exponentiation, modulo, bitwise, or shift operations). It verifies the finite combinatorial, prefix-coder, `Q_fin` binary-enumeration, and syntactic-quantifier core of `PROOF.md` (a finite Python script cannot formalize $\mathsf{ZFC}$, $\mathsf{PD}$, or transfinite induction).

## Scope, Assumptions, and Open Refinements

- **Assumptions:** Part (1) holds outright in $\mathsf{ZFC}$. Parts (2)–(5) hold in $\mathsf{ZFC} + \mathbf{\mathrm{Det}}(\mathbf{D}_2(\mathbf{\Sigma}^1_1))$ (and hence in $\mathsf{ZFC} + \mathsf{PD}$), and unprovability in $\mathsf{ZFC}$ assumes $\mathrm{Con}(\mathsf{ZFC} + \mathbf{\mathrm{Det}}(\mathbf{D}_2(\mathbf{\Sigma}^1_1)))$ (implied by $\mathrm{Con}(\mathsf{ZFC} + \mathsf{PD})$, which follows from $\mathrm{Con}(\mathsf{ZFC} + \text{infinitely many Woodin cardinals with a measurable cardinal above them})$, Martin–Steel 1989).
- **Still open (not claimed here):** (1) whether $\mathsf{ZFC} + V = L$ proves $\Sigma^1_3$-completeness (full independence from $\mathsf{ZFC}$); (2) whether, under $\mathsf{ZFC} + \mathsf{PD}$, $I_{\Sigma}(\mathcal{M}, \alpha)$ ($\alpha > 2$), $I_{\Pi}(\mathcal{M}, \alpha)$ ($\alpha > 2$), and $I_{\mathrm{Borel}}(\mathcal{M})$ lie in $\Pi^1_2$ (and are $\Pi^1_2$-complete, as proved for $I_{\Pi}(\mathcal{M}, 2)$) or lie strictly above $\Pi^1_2$ (up to $\Delta^1_3$); (3) whether $\mathbf{\mathrm{Det}}(\mathbf{D}_2(\mathbf{\Sigma}^1_1))$ (already achieved by Lemma 4) can be lowered further to $\mathbf{\mathrm{Det}}(\mathbf{\Sigma}^1_1)$ or $\mathbf{\mathrm{Det}}(\mathbf{\Pi}^1_1)$.
- Not externally peer-reviewed and not formalized in Lean 4.
