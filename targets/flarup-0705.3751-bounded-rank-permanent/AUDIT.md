# Blind Adversarial Audit: `flarup-0705.3751-bounded-rank-permanent`

- **Auditor:** `audit-6` (Pro, blind — did not read `notes/*` or author/checker commentary)
- **Files audited:** `TARGET.md`, `PROOF.md`, `verify.py`, and primary source `tools/.arxiv_cache/eprint/0705.3751/formulas.tex` (`arXiv:0705.3751v1`)
- **Date (UTC):** 2026-12-04
- **Pass 1 Verdict:** FAIL (returned to `@attack-3` with blocking issues in Theorem 3(3), §4 Theorem 1(1), citation, and `verify.py` coverage)
- **Pass 2 Verdict:** **PASS** (all Pass-1 blocking and secondary defects cleanly repaired and independently verified; ready for Gate 3)

---

## Pass 2 Verification Summary

Every Pass-1 issue has been verified repaired in `PROOF.md` and `verify.py`:

1. **Theorem 3(1)–(3) & §6.1 (`PROOF.md` L36–40, L220–225):**
   - Explicit $r \ge 1$ condition added to $(m+1)^{4r-2}$ and $(m+1)^{4r^2-1}$ bounds (with $r = 0 \implies M \equiv 0$ noted).
   - Theorem 3(3) and §6.1 now distinguish accurately between:
     - **factored depth-5 ($\Sigma\Pi\Sigma\Pi^{[2]}\Sigma$):** top fan-in $\le (m+1)^{4r^2-1}$, second-layer product fan-in $m$, third-layer sum fan-in $\le 4r^2$, fourth-layer product fan-in $\le 2$, fifth bottom affine-linear $\Sigma$ layer, wire size $O(n \cdot r^2 m^{4r^2})$ (or $O(r^2 m^{4r^2} + n m r)$ with shared $2mr$ bottom linear forms); and
     - **expanded depth-4 ($\Sigma\Pi\Sigma\Pi^{[2]}$):** third-layer sum fan-in $\le \binom{n+2}{2}$, bottom product fan-in $\le 2$, total size $O(n^2 m^{4r^2})$, polynomial in $m$ and $n$ for every fixed $r \ge 1$.
2. **Theorem 1(1) §4 (`PROOF.md` L122, L128–130, L141):**
   - **Lemma 3 hypothesis on $\mathcal{L}$ (L122):** Now explicitly proves $\mathrm{rank}_K(\gamma C_0 + \sum_v \alpha_v E_v) \le 2$ for both $\gamma \ne 0$ and $\gamma = 0$ (via $t C_0 + \sum_v \alpha_v E_v = t M(\alpha/t)$ for infinitely many $t \in K \setminus \{0\}$, hence at $t = 0$).
   - **Case I.1 (L128–130):** Drops the false $p_2|_{\overline{A}} \ne 0$ premise; proves $\ell_{2,j} = c_j \in K$ via linear independence of $\mathbf{1}_A, p_2$ applied to the constant vector $M[*, j] - v\mathbf{1}_A$, notes that $p_2|_{\overline{A}} = 0$ forces the first bullet, and notes $\overline{A} \ne \emptyset$ in the second bullet.
   - **Case I.2 (L141):** Accurately handles both $\mathrm{char}(K) \ne 2$ (excluding $(v, v)$ via $2v$ and $(v, -v)$ via $-v$) and $\mathrm{char}(K) = 2$ (where $-v = v$ and $v + v = 0 \in K$, allowing $(\alpha_j, \beta_j) = (v, v)$, which still involves a single variable and vanishes at $0$).
3. **Primary-source fidelity (`PROOF.md` L4):**
   - Now accurately cites `arXiv:0705.3751v1` (`formulas.tex`) §1 (L184–189), §2.3 (L326–337), Theorem `treewidthchar` (L351–365), and commented `\section{Conclusions}` immediately following §4 (L1010–1016). *(Note for `TARGET.md` owner `scout-1`: update `§8` to commented `\section{Conclusions}` when updating `TARGET.md` status.)*
4. **Exact zero-float `verify.py`:**
   - Removed dead variables `M_IIIB` / `M_IIIB_valid`, added Case I.1 with $p_2|_{\overline{A}} = 0$ (`M_I1`), char-2 Case I.2 with $(\alpha_j, \beta_j) = (v, v)$ (`M_I2_char2`), nontrivial Case III.B with cross-Hessian rank $2$ in char $0$ and char $2$ (`M_IIIB`), and char-2 checks on `M_IIIA` and `M_IV`.
   - Independent rerun via `.venv/bin/python targets/flarup-0705.3751-bounded-rank-permanent/verify.py` exits `0` with `PASS`; independent AST check confirms zero `float` literals/calls and zero `/` true divisions (`AST_ZERO_FLOAT_AND_DIV_OK`).

---

## Independently Verified Components (Pass 1 + Pass 2)

- **Lemma 1** (Schur-complement $\mathrm{ncrk} \le 2r$ decomposition & Valiant sparsity over infinite $K$): verified.
- **Lemma 2** (Barvinok permanent & BEST-theorem Hamiltonian identities over any commutative ring $\mathcal{R}$): verified.
- **Theorem 1(3) & Theorem 2(2)** (char $p > 0$ sharp vanishing thresholds $m > r(p-1)$ for $\mathrm{per}$ and $m > rp$ for $\mathrm{ham}$): verified.
- **Lemma 3 & Theorem 1(1)** (self-contained rank-$\le 2$ linear matrix space classification + cross-Hessian rank $\le 9$ bound over every field including char $2$): verified.
- **Lemma 4, Theorem 1(2), Theorem 2(1)** (rank-$\le 3$ Valiant-projection permanent universality & bipartite rank-$\le 4$ Hamiltonian universality over algebraically closed char $0$): verified.
- **Theorem 3(1)–(3)** ($\Sigma\Pi\Sigma$ equivalence & rank collapse for affine-linear $\mathrm{per}$; cyclotomic rank-$2$ strict separation from $\Sigma\Pi$; depth-5 factored & depth-4 expanded compilations for bounded-rank $\mathrm{ham}$): verified.
