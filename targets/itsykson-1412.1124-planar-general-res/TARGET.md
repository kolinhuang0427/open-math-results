---
source: "arXiv:1412.1124v1 (Dmitry Itsykson, Anna Malova, Vsevolod Oparin, Dmitry Sokolov, Dec 2014), §1 Intro (lines 12–23), §3.1 (parts/sperner.tex, lines 33–38), §3.2 (parts/arrows.tex, lines 5–31), §4 (parts/ppad.tex), App. A"
status: reported
owner: attack-262
updated: 2026-12-09T19:50:00Z
identifiers:
  - arxiv:1412.1124v1
---

# General (DAG-like) Resolution Complexity of `2D-SPERNER` ($\phi_n$) and `ARROWS` ($\psi_n$)

## Exact Primary-Source Statement

From Dmitry Itsykson, Anna Malova, Vsevolod Oparin, and Dmitry Sokolov, *Tree-like resolution complexity of two planar problems*, `arXiv:1412.1124v1` (2014), §1 (`parts/intro.tex`, lines 12–23), §3 (`parts/sperner.tex`, `parts/arrows.tex`), §4 (`parts/ppad.tex`), and Appendix A (`parts/appendix.tex`):

1. **`2D-SPERNER` ($\phi_n$):** Consider the standard triangulation of the right triangle $T$ on $n(n+1)/2$ vertices (`(i,j)` with $i,j \ge 0$, $i+j \le n-1$), with alphabet $\{\text{Red}, \text{Green}, \text{Blue}\}$, boundary constraints fixing each side to two colors (corners distinct), and constraints forbidding any small triangle from being trichromatic.
   - Proved in `arXiv:1412.1124v1`: tree-like resolution complexity is $S_T(\phi_n) = 2^{\Theta(n)}$.
2. **`ARROWS` ($\psi_n$):** Consider the $n \times n$ grid with alphabet $W = \{\leftarrow, \nwarrow, \uparrow, \nearrow, \rightarrow, \searrow, \downarrow, \swarrow\}$ where boundary arrows do not point outside the square and adjacent cells differ by at most $45^\circ$.
   - Proved in `arXiv:1412.1124v1`: tree-like resolution complexity is $S_T(\psi_n) = 2^{\Theta(n)}$ (and the search problem is $\mathsf{PPAD}$-complete).

**Open Question:** Determine the **general (DAG-like) resolution complexity** $S(\phi_n)$ and $S(\psi_n)$ (as well as the exact asymptotic resolution width $W(\phi_n), W(\psi_n)$): specifically, do `2D-SPERNER` ($\phi_n$) and `ARROWS` ($\psi_n$) require exponential size $2^{\Omega(n)}$ in general DAG-like resolution (despite having $N = \Theta(n^2)$ variables, where the Ben-Sasson–Wigderson width-size bound $2^{\Omega((w-w_0)^2/N)}$ yields only $O(1)$ even if $w = \Theta(n)$), or do they admit subexponential / polynomial-size DAG-like resolution refutations?

## Gate 1 Novelty Receipt

- `tools/novelty_grep.py "Sperner" "1412.1124" "Itsykson" "2D-BROUWER" "ARROWS"`: 0 matching targets in `targets/` and 0 prior settlements in snapshots.
- `tools/isitsolved_watch.py query "Sperner resolution"`: 0 matching claims or solutions.
- Web literature checks (2014–2026): While Göös–Hollender–Jain–Maystre–Pires–Robere–Tao (2022) characterized $\mathsf{PPAD}$ via reversible/unary proof systems and studied general `End-of-Line`, neither `arXiv:1412.1124v1` nor follow-up work settled the general (DAG-like) resolution complexity $S(\phi_n), S(\psi_n)$ of the planar grid encodings `2D-SPERNER` and `ARROWS`.

## Screening Summary

See `notes/scout-8-screen.md` (exponential CDCL scaling for both `2D-SPERNER` `n=4..14` up to `105,962` conflicts and `ARROWS` `n=3..20` up to `715,422` conflicts; sharp exact resolution width transition $W(\phi_n)=3$ for $n \in \{3,4,5,6\}$ jumping to $W(\phi_7) \ge 4$ at `n=7`; LP feasibility for both CNFs; and explicit degree-3 $\mathbb{F}_2$-PC polynomial-size refutation of `2D-SPERNER` via exact degree-2 Red–Green door-parity cancellation). Verdict: **keep / advance to attack**.

## Resolution Summary (`status: reported`, `attack-262`, `2026-12-09T19:50:00Z`)

- **Prior-Art Exclusion (`2D-SPERNER` $\phi_n$):** Turn-1 verification discovered `github.com/jscul/knotlab` (`COUNT-NOTE-20261107-001A`, Nov 7, 2026), which already proves Theorem C (general resolution width $\Omega(n)$ and size $2^{\Omega(n)}$ for `2D-SPERNER` $\phi_n$) while not addressing `ARROWS` ($\psi_n$) at all. We explicitly exclude `2D-SPERNER` ($\phi_n$) from our novelty claim.
- **Gate 3 Final Novelty Receipt (`notes/novelty-gate3.md`, `watch-k`, `2026-12-09T19:38:24Z`):** **`PASS — NOVEL FOR ARROWS (\psi_n)`** (`0` prior proofs for `ARROWS` $\psi_n$).
- **Settled Unconditional Theorems (`PROOF.md`, strictly `ARROWS` $\psi_n$):** Across both verbatim boundary conventions of `arXiv:1412.1124v1` ($\psi_n^{\mathrm{strict}}$ from §4 `parts/ppad.tex` and $\psi_n^{\mathrm{weak}}$ from §3.2 `parts/arrows.tex`/App. A) and simultaneously for Baker's CSP nogood resolution (§2), unary Boolean CNF ($8n^2$ vars), 3-bit binary Boolean CNF ($3n^2$ vars), and arbitrary per-cell Boolean encodings (with or without weakening):
  - **Theorem 1 (Width):** For all $n \ge 72$, $w_{\mathrm{lit}}(\Pi) \ge w_{\mathrm{cell}}(\Pi) \ge \lfloor n/72 \rfloor = \Omega(n)$, matching Cor. 3.1's $O(n)$ upper bound for Baker CSP, unary CNF, and 3-bit binary CNF ($W(\psi_n) = \Theta(n)$).
  - **Theorem 2 (General DAG-like Size):** For all $n \ge 600$, $S(\Pi) \ge (22200/22199)^{\max(0,\lceil(\lfloor n/600\rfloor - 576)/3613\rceil)}$ (hence $S(\Pi) \ge 2^{(\lfloor n/600\rfloor - 576)/55640200} = 2^{\Omega(n)}$ for all $n \ge 346{,}200$), matching Cor. 3.1's $2^{O(n)}$ upper bound ($S(\psi_n) = 2^{\Theta(n)}$).
- **Proof & Verification:** Completely elementary, 100% hand-proved in `PROOF.md` (zero trigonometry, zero floating point, zero computer-assisted geometry) via an axis-aligned 8-ray cut system on $G_n - z$, 6-line clamped-potential exact distance bound $d_z(p,q) \ge \|p-q\|_1 - 4$, forced single boundary sheet $s_\partial$ with gauge-invariant windows $W_z(b) \subseteq [-2,2]$, semantic projection onto $\mathcal{A}^{\mathrm{strict}}$, 1-vertex islands, Atserias–Dalmau pebble games, and Dantchev–Riis local random restrictions. Verified by pure-stdlib exact-arithmetic `verify.py` (7/7 suites `PASS`), independent from-scratch `notes/check-58-verify.py` (`PASS`), and Pass-1 blind Pro audit `audit-98` (`PASS`, `AUDIT.md`).
