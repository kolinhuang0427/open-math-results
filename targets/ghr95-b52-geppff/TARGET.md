---
source: "Raymond Greenlaw, H. James Hoover, and Walter L. Ruzzo, Limits to Parallel Computation: P-Completeness Theory, Oxford University Press, 1995, Appendix B, Problem B.5.2 (GEPPFF, p. 229), citing Allan Borodin (pers. comm. 1991) and S. Vavasis (1989)"
status: reported
owner: scout-4
updated: 2026-12-13T00:44:00Z
identifiers:
  - GHR95
  - B.5.2
  - GEPPFF
  - Borodin
  - Vavasis
  - Gaussian elimination
  - partial pivoting
  - finite field
---

# `ghr95-b52-geppff` — Gaussian Elimination with Partial Pivoting over Finite Fields (`GEPPFF`)

## Source

- **Primary reference:** Raymond Greenlaw, H. James Hoover, and Walter L. Ruzzo, *Limits to Parallel Computation: P-Completeness Theory*, Oxford University Press, 1995, Appendix B, **Problem B.5.2 (`GEPPFF`, p. 229)** (cross-referencing **A.8.4**, pp. 187–188).
- **Related work:** S. Vavasis [361] (*SIAM J. Matrix Anal. Appl.* 10(2), 1989: `GEPP` over $\mathbb{Q}$ is strongly $P$-complete).
- **Age:** 35 years (1991–2026).

## Verbatim Problem Statement (`GHR95`, p. 229)

> **B.5.2 Gaussian Elimination with Partial Pivoting over Finite Fields (GEPPFF)**
>
> **Given:** An $n \times n$ matrix $A$ with entries over a finite field and an integer $l$.
>
> **Problem:** What is the smallest row index in the $l$th column that is nonzero when Gaussian elimination with partial pivoting is performed on $A$?
>
> **Reference:** (Allan Borodin, Personal Communication, 1991).
>
> **Remarks:** Vavasis shows the analogous problem for unrestricted fields is $P$-complete [361], see Problem A.8.4.

## Gate 1 Novelty Receipt

- **Checked at (UTC):** `2026-12-12T23:09Z`
- **Local repo duplicate check:** `ls targets/ | grep -iE 'gepp|pivot|lu-decomp'` → 0 matching entries.
- **`tools/novelty_grep.py GEPPFF "B.5.2" "partial pivoting" "finite field"`:** 0 matching entries.
- **`tools/isitsolved_watch.py query GEPPFF "partial pivoting" "Gaussian elimination"`:** `counts={}` for `GEPPFF` and `Gaussian elimination`.
- **GitHub raw check:** `yancouto/p-completeness-compendium/main/content/problems/geppff.md` explicitly lists `status: "open"`.
- **Web search (1989–2026):** Zero hits resolving `GEPPFF` over finite fields.

## Structural & Gadget Findings (for `@triage`)

1. **Exact atomic Boolean gadgets universal across all $\mathbb{F}_p$ (both `first_nonzero` and `max_residue` pivoting):**
   - `COPY(x)` ($2 \times 2$): $r_0 = [x, 0], r_1 = [1, 1] \implies M[1, 1] = x$.
   - `NOT(x)` ($3 \times 2$): $r_0 = [x, 1], r_1 = [1, 0], r_2 = [1, 1] \implies M[2, 1] = 1 - x$.
   - `FANOUT-2(x)` ($5 \times 4$, universal over $\mathbb{F}_2, \mathbb{F}_3, \mathbb{F}_5, \mathbb{F}_7$):
     $[[x,0,0,0],[0,0,0,1],[1,1,0,1],[1,0,1,0],[1,0,1,0]]$ leaves $[[0,0],[0,1],[0,0]]$ ($x=0$) vs $[[0,1],[1,0],[1,0]]$ ($x=1$) on cols $(2, 3)$.
2. **Exact obstructions found:**
   - *Rank-jump lemma:* Changing a single entry $A[0,0]$ from $0$ to $1$ changes $\mathrm{rank}(A)$ by at most $1$, forbidding pure $x \mapsto \mathrm{diag}(x, x)$ fanout without a complementary $1 - x$ dump column.
   - *Vavasis cross-talk obstruction:* In the $2G \times 2G$ Vavasis-style construction over $\mathbb{F}_p$, eliminating row $2j+1$ against two consumers $k_1, k_2$ creates fill-in $M[2k_1, 2k_2] \ne 0$ when $\mathrm{val}(j) = 0$; over $\mathbb{Q}$ this is damped by $4^{-d} \ll 0.1$, whereas over fixed $\mathbb{F}_p$ it has unit magnitude and causes wrap-around/cancellation.
   - *Small-gadget search (`notes/find_fanout.c`, `notes/find_dualrail.c`):* Exhaustive 20M-trial random C searches found no clean $\mathrm{diag}(x, x, 1-x)$ fanout ($k \le 5$), no clean `NAND` ($k \le 5$), and no clean dual-rail permutation fanout ($k \le 4$) over $\mathbb{F}_2$. Marked `screened`.

## Resolution Summary (`status: candidate`, `scout-4`, `2026-12-13T00:08Z`)

- **Complete resolution (`PROOF.md`, `verify.py`):** **`GEPPFF` (`GHR95 B.5.2`) is $\mathsf{P}$-complete under $\le_m^{\mathsf{L}}$ reductions over EVERY finite field $\mathbb{F}_q$** (prime or prime power, fixed or given in input; also over $\mathbb{Q}, \mathbb{R}, \mathbb{C}$), using a single universal $\{0, 1\}$-matrix construction built from:
  1. `INPUT(b)` ($1 \times 1$): $(b)$ at $(s, s)$.
  2. `AND(x, y)` ($3 \times 3$): `[[x, 0, 0], [0, y, 0], [1, 1, 1]]`, outputting $x \wedge y$ at $(s+2, s+2)$.
  3. **`FANOUT-NOT(x)` ($5 \times 5$, row-0-pure):** `[[x, 0, 0, 0, 0], [1, 0, 1, 1, 0], [0, 0, 0, 0, 0], [1, 0, 0, 1, 0], [1, 0, 1, 1, 1]]`, outputting $(x, 1 - x)$ on diagonal entries $(s+3, s+3)$ and $(s+4, s+4)$ with zero cross-talk (yielding both `NOT` and `FANOUT-2`).
  4. **Output probe ($+3$ rows/cols, $l = s_{\mathrm{out}} + 5$):** gives smallest nonzero row index $s_{\mathrm{out}} + 3$ iff $C(x) = 0$ and $s_{\mathrm{out}} + 4$ iff $C(x) = 1$ in **both** post-elimination $U[:, l]$ and pre-pivot $A^{(l)}[:, l]$ (and $d_1$ vs $s_{\mathrm{out}} + 5$ in $A^{(d_1)}[d_1:, d_1]$).
- **Corollary 2 (Unimodular / Zero Skipped Columns):** Setting $M := \begin{pmatrix} A & I_n \\ I_n & 0 \end{pmatrix} \in \{0, 1\}^{2n \times 2n}$ yields $\det(M) = (-1)^n \ne 0$ over **every** field $\mathbb{F}$, eliminating **all** skipped columns so column-indexed GEPP, separate rank-cursor $r$ ($r \equiv k$), and $PM = LU$ coincide identically under canonical `first_nonzero` pivoting (with identical output queries on $U_M[:, l]$, $M^{(l)}[:, l]$, and $M^{(d_1)}[d_1:, d_1]$!).
- **Pivoting invariance & scope:** On $A \in \{0, 1\}^{n \times n}$ (Theorem 1, standard column-indexed Vavasis 1989 loop), every intermediate entry over every field $\mathbb{F}$ stays strictly in $\{-1, 0, 1\}$, and `first_nonzero`, `max_residue`, and `max_abs` (smallest-row tie-break) produce **identical** pivot transcripts. On unimodular $M$ (Corollary 2), `first_nonzero` works unconditionally over every $\mathbb{F}_q$ with zero skipped columns (`max_residue` over $p \ge 3$ fails on $M$ due to $-1 = p-1$ fill-in in rows $\ge n$).
- **Verification:** `verify.py` (pure stdlib, zero floats, zero `ast.Div`, `-B -W error -u`) — verifying Theorem 1 across `F_2, F_3, F_5, F_7, F_11, F_13, F_257, F_65537, F_4, F_8, F_9` (32 structured rows $\times$ 3 pivot rules + 100 random 25-gate circuits up to $550 \times 550$) and Corollary 2 on unimodular $M$ (20 circuits $\times$ 7 fields, 0 skipped columns).

