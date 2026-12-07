---
source: "M. D. Atkinson & N. M. Stephens, Linear Algebra Appl. 27:1-8 (1979); M. D. Atkinson & S. Lloyd, Bounds on the ranks of some 3-tensors, Linear Algebra Appl. 31:19-31 (1980); restated in Bruzda-Friedland-Zyczkowski arXiv:1912.06854v4 §4.6 eq. (4.28) and Buczynski-Michalek arXiv:2611.34052v1 eq. (1.2)"
status: reported
owner: attack-92
updated: 2026-12-07T12:13:00Z
identifiers:
  - "Atkinson-Lloyd-1980"
  - "arXiv:1912.06854v4"
  - "arXiv:2611.34052v1"
  - "arXiv:2609.05648v1"
---

# Exact Maximum Tensor Rank of $4 \times 4 \times 4$ Tensors over $\mathbb{C}$

## Exact Quoted Statement

Determine the exact maximal tensor rank $\operatorname{MaxR}_{\mathbb{C}}(4,4,4) = \max\{\mathbf{R}_{\mathbb{C}}(T) : T \in \mathbb{C}^4 \otimes \mathbb{C}^4 \otimes \mathbb{C}^4\}$ over $\mathbb{C}$ (Bruzda–Friedland–Życzkowski `arXiv:1912.06854v4` §4.6 eq. (4.28), `rank_KZ22.tex` line 1512 & Buczyński–Michałek `arXiv:2611.34052v1` eq. (1.2)):

> "$r_{\textrm{max}}(4,4,4) \le 10, \quad r_{\textrm{gen}}(4,4,4) = 7$."
> (`arXiv:1912.06854v4`, §4.6, eq. (4.28); upper bound due to Atkinson–Stephens 1979 / Atkinson–Lloyd 1980.)

Open problem: determine whether $\operatorname{MaxR}_{\mathbb{C}}(4,4,4)$ equals $7, 8, 9$, or $10$ (in contrast to $\mathbb{F}_2$, settled at $9$ in Sept 2026 by `arXiv:2609.05648v1`).

## Origin Year & P-vs-NP Connection

1979–1980 (Atkinson–Stephens 1979, Atkinson–Lloyd 1980). Governs the worst-case vs. generic gap in bilinear circuit / tensor rank complexity ($M_2 \in \mathbb{C}^{4\times 4\times 4}$ sits at generic rank $7$), testing whether exceptional algebraic degenerations in $(\mathbb{C}^n)^{\otimes 3}$ can exceed parameter-counting generic rank $7$ in the smallest unresolved cubic dimension $n=4$ (after $\operatorname{MaxR}_{\mathbb{C}}(3,3,3) = 5 = r_{\mathrm{gen}}(3,3,3)$).

## Gate 1 Receipt (Checked 2026-11-29T00:48Z)

- Local & tracker checks: `tools/novelty_grep.py` (only `Arxiv/0805.3777` general `isMaxRank_le_two_mul_isGenericRank` and `2609.05648` for $\mathbb{F}_2$), `tools/isitsolved_watch.py query "4x4x4"` (`0` matches).
- Literature through Nov 2026:
  - Jason Yang (`arXiv:2609.05648v1`, Sep 2026) resolved $\operatorname{MaxR}_{\mathbb{F}_2}(4,4,4) = 9$ over $\mathbb{F}_2$, leaving $\mathbb{C}$ open.
  - Buczyński–Michałek (`arXiv:2611.34052v1`, Nov 25, 2026) proved the asymptotic theorem $\operatorname{MaxR}_{\mathbb{F}}(n,n,n) = n^2/3 + O(n^{3/2})$ for $n \ge 64$ and finite bound $B(4) = 12$, explicitly citing Atkinson–Lloyd's $\operatorname{MaxR}_{\mathbb{C}}(4,4,4) \le 10$ as the sharp classical bound at $n=4$. Exact value in $[7,10]$ over $\mathbb{C}$ remains open.

## Candidate Resolution Summary (`attack-92`, 2026-12-07T11:34:00Z)

In [PROOF.md](PROOF.md) and exact pure-stdlib verifier [verify.py](verify.py), we strictly improve **both** endpoints of the 46-year-old Atkinson–Lloyd interval $[7, 10]$ to **$8 \le \operatorname{MaxR}_{\mathbb{C}}(4,4,4) \le 9$** and completely resolve the singular-slice regime at rank $\le 8$:

1. **Theorem 1 ($\operatorname{MaxR}_{\mathbb{C}}(4,4,4) \le 9$):** Unconditional elementary proof improving Atkinson–Lloyd (1980)'s upper bound of $10$ to $9$ (via a universal diagonal perturbation lemma, rank-$1$ diagonalizable perturbation of all non-$(J_2(\alpha)\oplus J_2(\alpha))$ Jordan forms, a $10$-line proof that no $3$D subspace of $\mathfrak{sl}_4(\mathbb{C})$ consists solely of $J_2(\alpha)\oplus J_2(\alpha)$ matrices, and a Schur-complement skew-symmetry argument for singular slice spaces; single classical external input: $\operatorname{MaxR}_{\mathbb{C}}(4,4,3) \le 7$, Sumi–Miyazaki–Sakata 2010 Theorem 4.5).
2. **Theorem 2 ($\operatorname{rank}_{\mathbb{F}}(T^*) = 8$ over every field $\mathbb{F}$):** Self-contained proof that the explicit $\{-1,0,1\}$ tensor $T^* = (I_4; E_{13}+E_{24}; E_{14}; E_{12}-E_{34}) \cong \Lambda(\mathbb{F}^2)$ has rank $\ge 8$ over every field $\mathbb{F}$ (2-step substitution + 6-line dimension-counting proof that no rank-$1$ perturbation of $J_2(0)\oplus J_2(0)$ is diagonalizable), matched by an explicit $\{-1,0,1\}$ rank-$8$ decomposition over $\mathbb{Z}$. (Honest attribution: over $\mathbb{C}$, $\operatorname{rank}_{\mathbb{C}}(\Lambda(\mathbb{C}^2)) \ge 8$ is also an implicit corollary of Bläser 2000 on algebras of minimal rank, though unrecorded in BFŻ `1912.06854v4` and BM `2611.34052v1`.)
3. **Theorem 3 (Complete Singular-Slice Theorem):** Every $T \in \mathbb{C}^{4\times 4\times 4}$ with $f_A \equiv 0$, $f_B \equiv 0$, or $f_C \equiv 0$ satisfies $\operatorname{rank}_{\mathbb{C}}(T) \le 8$.

**Honest scope:** Exact determination between $8$ and $9$ remains open; see `PROOF.md` §1.3 for the exact remaining obstruction.

**Gate 2 novelty:** Passed by `watch-e` (`2026-12-07T09:55Z`, [notes/novelty-gate2.md](notes/novelty-gate2.md)); ready for Gate 2 novelty check on the new upper bound $\le 9$ / exact witness $\ge 8$, independent check, and blind Pro audit.
