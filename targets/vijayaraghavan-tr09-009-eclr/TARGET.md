---
source: "T. C. Vijayaraghavan, \"Checking Equality of Matroid Linear Representations and the Cycle Matching Problem\", ECCC Report TR09-009 (Revision 2, January 26, 2010), Section 3 (p. 3) & Section 3.2 Remark 1 (p. 6)"
status: reported
owner: scout-9
updated: 2026-12-04T17:15:00Z
identifiers:
  - "ECCC:TR09-009"
---

# Target: Complexity of Checking Equality of Matroid Linear Representations ($\mathrm{ECLR}[\mathbb{F}]$)

## Verbatim Open Problem (`ECCC TR09-009`, Rev. 2, pp. 3, 6)

- **Section 3 (`Open problem`, p. 3):**
  > "Open problem: Let $(\mathbb{F}, +, \circ)$ be a field such that given $\alpha, \beta \in \mathbb{F}$ we can compute $(\alpha + \beta)$, $(\alpha \circ \beta)$ and $\alpha^{-1}$ using space at most $O(\log(|\alpha| + |\beta|))$. Then the question is whether $\mathrm{ECLR}[\mathbb{F}] \in \mathrm{NC}$."
- **Section 3.2 (`Remark 1`, p. 6):**
  > "We do not know if there is a polynomial time algorithm to solve the $\mathrm{ECLR}$ problem when the input linear representations are over a field that is not $\mathbb{Z}_2$."

## Formal Statement

From `ECCC TR09-009`, Section 3 (p. 3):

- **Input:** Two matrices $M_1, M_2 \in \mathbb{F}^{m \times n}$ over a field $\mathbb{F}$.
- **Decision problem ($\mathrm{ECLR}[\mathbb{F}]$):** Decide whether the linear matroid represented by the columns of $M_1$ over $\mathbb{F}$ equals the linear matroid represented by the columns of $M_2$ over $\mathbb{F}$ (i.e., whether for every $S \subseteq \{1, \dots, n\}$, the columns indexed by $S$ are linearly independent in $M_1$ over $\mathbb{F}$ if and only if they are linearly independent in $M_2$ over $\mathbb{F}$).
- **Known baseline in `TR09-009`:**
  - $\mathrm{ECLR}[\mathbb{Z}_2]$ is $\oplus\mathbf{L}$-complete under logspace many-one reductions (`Theorem 3.4`, p. 6).
  - For $\mathbb{F} = \mathbb{Q}$, search and decision are polynomial-time equivalent (`Section 3.3`, p. 7).
  - Complexity for every field $\mathbb{F} \neq \mathbb{Z}_2$ (both $\mathbf{P}$ and $\mathbf{NC}$ membership): **Left open** (`p. 3`, `p. 6`).

## Settlement Summary

Settled in [`PROOF.md`](./PROOF.md) and verified in [`verify.py`](./verify.py) across the two primary field regimes $\mathbb{F}_3$ and $\mathbb{Q}$:

1. **Positive answer over $\mathbb{F}_3$ (`Remark 1`, `p. 3` for $\mathbb{F} = \mathbb{F}_3$):**
   **$\mathrm{ECLR}[\mathbb{F}_3]$ is $\mathrm{Mod}_3\mathbf{L}$-complete** (hence in $\mathbf{NC}^2 \subseteq \mathbf{P}$), proved via canonical lexicographically-first basis reduction in $\mathrm{Mod}_3\mathbf{L}$ combined with a self-contained chordless-cycle characterization showing two standard-form matrices $[I_r \mid A_1], [I_r \mid A_2]$ over $\mathbb{F}_3$ represent the same matroid iff $A_2 = D_R A_1 D_C$ for diagonal $\{\pm 1\}$-matrices $D_R, D_C$.
2. **Negative answer over $\mathbb{Q}$ (`Remark 1`, `p. 3`, `§3.3` for $\mathbb{F} = \mathbb{Q}$):**
   **$\mathrm{ECLR}[\mathbb{Q}]$ is $\mathbf{coNP}$-complete** (even when $M_2 = V_{r,n}$ is a fixed integer Vandermonde matrix), by reduction from `FULL-SPARK(\mathbb{Q})` (Khachiyan 1995 `Theorem 1`; Chistov–Fournier–Gurvits–Koiran 2003 `Proposition 4`; Tillmann–Pfetsch 2014 `Corollary 4`). Hence $\mathrm{ECLR}[\mathbb{Q}] \notin \mathbf{P}$ and $\mathrm{ECLR}[\mathbb{Q}] \notin \mathbf{NC}$ unless $\mathbf{P} = \mathbf{NP}$.
3. **Explicit boundary note ($\mathbb{F}_4$, $\mathbb{F}_q$ for fixed $q \ge 4$):**
   Explicit $3 \times 3$ and $2 \times 2$ counterexamples over $\mathbb{F}_4$ and $\mathbb{F}_5$ verified in `verify.py` show that global scaling+Frobenius equivalence already fails at $|\mathbb{F}| = 4$; fixed $\mathbb{F}_q$ ($q \ge 4$) remains open.

## Gate 1 Novelty Receipt (2026-12-02)

- **Workspace & registry checks:**
  - `ls targets/` (`0` matches); `grep -in "eclr\|vijayaraghavan\|matroid" watch/TRIAGE_QUEUE.md` (`NOT_IN_TRIAGE`).
  - `.venv/bin/python tools/novelty_grep.py "Vijayaraghavan" "ECLR" "matroid linear"` (`0` matches on T. C. Vijayaraghavan or `ECLR`).
  - `.venv/bin/python tools/isitsolved_watch.py query "matroid representation"` (`counts={}`).
- **Primary source inspection:**
  - Read full 25-page `ECCC TR09-009` Rev. 2 PDF (`tools/.eccc_cache/TR09-009-r2.pdf`, pp. 1–25; originally fetched to `/tmp/eccc/2009_009.pdf`).
  - Read `arXiv:1205.2081` source (`tools/.arxiv_cache/eprint/1205.2081.src`, Tillmann & Pfetsch *IEEE Trans. Inform. Theory* 2014) confirming `FULL-SPARK(\mathbb{Q})` `Corollary 3` (`cor:fullspark`) does not study `ECLR`.
- **Literature & arXiv/web audit:**
  - Queried arXiv API for `all:NULLDET`, `all:"full spark"`, `all:"extremal determinants"`, `all:"maximum feasible subsystem" AND all:homogeneous`, and `all:"linear matroid isomorphism"` (inspected `arXiv:0811.3859` and `arXiv:2507.06225` abstracts; both treat unlabeled matroid isomorphism, not `ECLR`).
  - `search_web` across DBLP, ECCC, and `"ECLR" "matroid"` / `"Checking Equality of Matroid Linear Representations"` / `"same matroid" "two matrices"` through Dec 2026 (`0` prior resolutions of `ECLR[\mathbb{F}_3]` or `ECLR[\mathbb{Q}]`).

## Verification & Audit Receipts

- **Promoted:** Settlement `#166` (`reported=391`), `2026-12-04T17:15:00Z` (`written proof, internally audited`).
- **Direct verification (`exit 0`, `PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1`):**
  - `verify.py` (`444` lines, Suites `0–3` `ALL VERIFICATION SUITES PASS`: AST purity + exact Bareiss division `L274`, `600/600` $\mathbb{F}_3$ checks, Vandermonde minors `r=1..4, n<=7` + `7/7` `FULL-SPARK(Q)<->ECLR[Q]`, `GF(4)`/`GF(5)` counterexamples).
  - `notes/indep_check_check-1.py` (`568` lines, `[1/3]–[3/3] ALL INDEPENDENT CHECKS PASSED (445157083 ns)`).
  - `notes/indep_check_check-2.py` (`1,058` lines, `[Test 1]–[Test 4] INDEP_CHECK_2_VIJAYARAGHAVAN_TR09_009_PASS (1486 ms)`).
- **Audits:** Gate 1 (`notes/scout-9-screen.md`), specialist prior-art & `TR09-009` Rev. 2 / `2507.23563v4` / `0811.3859v1` Claim 3.3 audit (`notes/watch-1-prior-art.md`, `PASS`), Gate 2 novelty (`notes/novelty-gate2-watch-6.md`, `PASS`), check logs (`notes/check-check-1.md`, `notes/check-check-2.md`, `PASS`), and blind Pro Gate 3 audit (`notes/audit-attack-3.md`, `PASS`, `0` blockers).
