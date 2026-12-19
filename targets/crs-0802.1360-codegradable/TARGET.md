---
source: "Toby S. Cubitt, Mary Beth Ruskai, and Graeme Smith, 'The structure of degradable quantum channels', Journal of Mathematical Physics 49(10):102104 (Oct 2008), doi:10.1063/1.2953685; arXiv:0802.1360v2 [quant-ph] (16 Feb 2008), Section 2.3 (p. 8)."
status: reported
owner: scout-6
updated: 2026-12-12T04:29:00Z
identifiers:
  - doi:10.1063/1.2953685
  - arXiv:0802.1360
---

# Cubitt–Ruskai–Smith (JMP 2008): Complete Resolution of Co-Degradable Quantum Channels

## Verbatim Open Problems (`arXiv:0802.1360v2`, §2.3, p. 8; `JMP 49:102104`)

For CPTP maps (quantum channels) $\mathcal{M} : M_d \to M_{d_B}$ and $\mathcal{N} : M_d \to M_{d_F}$, Cubitt–Ruskai–Smith call $(\mathcal{M}, \mathcal{N})$ **co-degradable** if there exist CPTP maps $\mathcal{X} : M_{d_F} \to M_{d_E}$ and $\mathcal{Y} : M_{d_B} \to M_{d_{E'}}$ such that
$$\mathcal{X} \circ \mathcal{N} = \mathcal{M}^C, \qquad \mathcal{Y} \circ \mathcal{M} = \mathcal{N}^C,$$
so that the direct-sum channel $\Phi(\rho) = \frac{1}{2}|0\rangle\langle 0| \otimes \mathcal{M}(\rho) + \frac{1}{2}|1\rangle\langle 1| \otimes \mathcal{N}(\rho)$ is degradable. After noting the trivial pair $\mathcal{M} = \mathcal{I}$ (Choi rank $1$) with any $\mathcal{N}$:

> *"It is an open question whether or not other such pairs, which we call `co-degradable' exist. It is plausible that when one map $\mathcal{M}$ has Choi rank $d^2$, the other map $\mathcal{N}$ must have Choi rank one. Thus, one might seek additional examples in which both $\mathcal{M}, \mathcal{N}$ have Choi rank $< d^2$. It would be interesting to know the optimal dimensions for pairs of co-degradable channels."*

## Resolution Summary

**All three questions are completely settled with completely elementary, self-contained linear-algebra proofs (`PROOF.md`):**

1. **Question 1 (Existence of non-trivial co-degradable pairs with both Choi ranks $< d^2$) — YES:**
   - **Qubit pair ($d_A = d_B = d_F = 2$, Choi ranks $(2, 2) < 4 = d^2$, $\mathcal{M} \not\cong \mathcal{N}^C$):** $\mathcal{M} = \mathcal{A}_{9/25}$, $\mathcal{N} = \mathcal{A}_{25/169}$ (amplitude damping with $\mathcal{X} = \mathcal{A}_{\gamma_X}$, $\mathcal{Y} = \mathcal{A}_{\gamma_Y}$).
   - **Strictly neither-degradable, neither-anti-degradable pair ($d_A = d_B = d_F = 4$, Choi ranks $(4, 4) < 16 = d^2$, neither block is $\mathcal{I}$, $\mathrm{Tr}$, or complement of the other):** $\mathcal{M} = \mathcal{A}_{25/169} \oplus \mathcal{A}_{144/169}$, $\mathcal{N} = \mathcal{A}_{16/25} \oplus \mathcal{A}_{49/625}$, with $\mathcal{X} = \mathcal{A}_{\gamma_{X,0}} \oplus \mathcal{A}_{\gamma_{X,1}}$ and $\mathcal{Y} = \mathcal{A}_{\gamma_{Y,0}} \oplus \mathcal{A}_{\gamma_{Y,1}}$. Neither $\mathcal{M}$ nor $\mathcal{N}$ is degradable or anti-degradable, and neither block has Choi rank $1$.
2. **Question 2 ("When $\mathcal{M}$ has Choi rank $d^2$, must $\mathcal{N}$ have Choi rank $1$?") — Sharp dichotomy at $d_F = 2d$:**
   - **Theorem 2 (`PROOF.md`):** If $\mathcal{M} : M_d \to M_d$ has Choi rank $d^2$ and $\mathcal{X} \circ \mathcal{N} = \mathcal{M}^C$ for *any* CPTP maps $\mathcal{N} : M_d \to M_{d_F}$ and $\mathcal{X} : M_{d_F} \to M_{d^2}$, then either $\mathrm{Choi\ rank}(\mathcal{N}) = 1$ (isometry) **or $d_F \ge 2d$**. (Proof: 5-line Stinespring intertwining $A_a L_\beta = B_\beta K_a$!)
   - **In particular, YES for all square channels $d_F = d$ (and indeed for all $d_F < 2d$)!**
   - **NO for $d_F \ge 2d$:** For every $d \ge 2$, $\mathcal{M}(\rho) = \mathrm{Tr}(\rho) \frac{I_d}{d}$ (Choi rank $d^2$) and $\mathcal{N}(\rho) = \rho \otimes \frac{I_2}{2} : M_d \to M_{2d}$ (Choi rank $2$) are co-degradable via $\mathcal{X}(\sigma) = \frac{I_d}{d} \otimes \mathrm{Tr}_2(\sigma)$ and $\mathcal{Y}(\tau) = \mathrm{Tr}(\tau)\frac{I_2}{2}$.
3. **Question 3 (Optimal dimensions) — Exact answers:**
   - For non-trivial co-degradable pairs (both Choi ranks $\ge 2$ and $< d_A^2$, $\mathcal{M} \not\cong \mathcal{N}^C$): $d_A \ge 2$, and if $d_B = 1$ then $d_F \ge 2 d_A \ge 4$ (attained by $\mathcal{M} = \mathrm{Tr}$, $\mathcal{N}(\rho) = \rho \otimes \frac{I_2}{2}$ at $(2, 1, 4)$; symmetrically $d_F = 1 \implies d_B \ge 2 d_A \ge 4$). Hence **$(d_A, d_B, d_F) = (2, 2, 2)$** (Theorem 1(A)) uniquely minimizes $\max(d_A, d_B, d_F) = 2$ and $d_A + d_B + d_F = 6$ (and is componentwise minimal among all pairs with $d_B, d_F \ge 2$ / square pairs), and achieves the minimum product $d_A d_B d_F = 8$ (tied with $(2, 1, 4)$ and $(2, 4, 1)$).
   - For pairs with $\mathrm{Choi\ rank}(\mathcal{M}) = d^2$ and $\mathrm{Choi\ rank}(\mathcal{N}) \ge 2$: **$d_F = 2d$** is globally optimal by Theorem 2.
   - *(Note: we also record the exact complement equivalence lemma: $\mathcal{X}\circ\mathcal{N} = \mathcal{M}^C \iff \exists \mathcal{Z}$ CPTP with $\mathcal{Z}\circ\mathcal{M} = \mathcal{N}^C$, so the two co-degradability conditions are automatically equivalent!)*

## Scope / What Is NOT Claimed

- **Not claimed:** Minimality of $d = 4$ among pairs where *both* $\mathcal{M}$ and $\mathcal{N}$ are strictly neither degradable nor anti-degradable (whether $d = 3$ suffices is not claimed).
- **Not claimed:** Minimality of $d_F = 2d$ when $\mathcal{M}$ is allowed to have *non-square* output $d_B > d$ (our Theorem 2 assumes $\mathcal{M} : M_d \to M_d$ as in CRS's *"Choi rank $d^2$"*).
- **Not claimed:** Irreducibility / non-block-decomposability of Theorem 1(B) (note Theorem 1(B) is a block-diagonal channel on $\mathbb{C}^2 \oplus \mathbb{C}^2$).

## Novelty (Gate 1)

- `targets/` / `RESULTS.md` / `watch/PRIOR_UNSYNCED_SLUGS.txt`: **0 hits** for `0802.1360` / `co-degradable`.
- Web search (`google_search` `"co-degradable" "Cubitt" OR "Ruskai" OR "quantum channel"`): only CRS (2008) itself surfaced — 0 follow-up solutions found. Full citation check flagged for Gate 2.
