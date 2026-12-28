# Independent Pro Audit — `forbes-guruswami-1411.7455-dimension-expanders` (R2)

**Target:** `targets/forbes-guruswami-1411.7455-dimension-expanders/`
**Audited files:** `TARGET.md`, `PROOF.md`, `verify.py`, `AUDIT.md` (blind audit; `notes/` was not read)
**Primary sources verified:**
1. Michael A. Forbes and Venkatesan Guruswami, *Dimension Expanders via Rank Condensers*, `arXiv:1411.7455` (`two-src-rk-cond.tex`, Definition `defn:dim-exp` L234–243, remark L245, and §Open Questions items 4–5, L969–971).
2. Published VoR PDF: *APPROX/RANDOM 2015*, *LIPIcs* Vol. **40**, pp. 800–814 (`LIPIcs.APPROX-RANDOM.2015.800.pdf`, SHA-256 `cdb26a90a4cad32e7411f6bd91f25bed0620278f0ff2954ea7a0f2411082bfea`), §5 Open Questions p. 812 (verbatim match).

**Verdict:** **PASS**
**Label:** `written proof, internally audited`
**Exact verification command:** `.venv/bin/python -B -W error -u targets/forbes-guruswami-1411.7455-dimension-expanders/verify.py`

---

## R2 Verification of All R1 Fixes

Every single gap identified in R1 has been cleanly and rigorously repaired in `PROOF.md`:

1. **R1 Gap 1 (`PROOF.md` L41 & L342):** Removed the false `(equivalently \mathsf{FP}^{\mathsf{NP}}_{\parallel}-complete)` claim. Now accurately states that computing $\alpha^*_{\mathbb{F}_q}(\mathcal{A})$ is **$\mathsf{FP}^{\mathsf{NP}[O(\log n)]}$-complete** under polynomial-time metric reductions (and belongs to $\mathsf{FP}^{\mathsf{NP}}_{\parallel}$ via $|\mathcal{F}_n| \le n^2$ parallel $\mathsf{NP}$ queries). Verified.
2. **R1 Gap 2 (`PROOF.md` L44 & L355):** Corrected the inverted inclusion to **$\mathsf{coAM} \subseteq \Sigma_2^P$** under GRH in both the theorem statement and the proof. Verified.
3. **R1 Gap 3 (`PROOF.md` L347–355):** Handled $\alpha \le 0$ (trivially YES) and $\alpha \lfloor n/2 \rfloor > n$ (trivially NO) upfront in deterministic polynomial time; in the remaining regime $0 < \alpha \le n / \lfloor n/2 \rfloor$, $r_k := \lceil \alpha k \rceil - 1$ satisfies $0 \le r_k \le n - 1$ (explicitly splitting $r_k = 0$ as `[A_1 X | ... | A_d X] = 0` vs. $1 \le r_k \le n - 1$ as `= U W`), guaranteeing $O(d n^2)$ variables and equations of polynomial bit-size. Added the explicit $O(\log n)$-parallel-repetition soundness amplification ($\le \frac{1}{3n}$) + Merlin index-selection argument placing the $k$-disjunction of $\mathsf{HN}$ instances in $\mathsf{AM}$ under GRH. Verified.
4. **R1 Gap 4 (`PROOF.md` L304):** Removed the nonexistent $w_1 \to b_{1, j_1}$ clause in Lemma 4.2's right-side $f_2$ ordering verification; sequence now accurately reads $r_{1, \cdot} \to a_{\cdot}$, $r_{2, \cdot} \to r_{1, \cdot}$, $w_2 \to b_{2, j_2} \in (r_{1, n-1}, r_{2, 0})$, $r_{3, \cdot} \to r_{2, \cdot}$, $w_3 \to b_{3, j_3} \in (r_{2, n-1}, r_{3, 0})$, and so on. Verified.

---

## Summary of Audited Mathematics & Independent Verification

- **Theorem 1 ($d \le 2$ in $\mathsf{P}$):** Field-independent polynomial-kernel characterization (Claim 1.1), characteristic-polynomial irreducibility characterization (Step 2), and deterministic $\mathsf{P}$ algorithm over $\mathbb{Q}, \mathbb{F}_q$ (and algebraically closed fields via field-oracle arithmetic). Verified airtight, including boundary pencils `(0, I)`, `(I, 0)`, `(0, 0)`, `(J, I)`, `(I, J)`, `(J, J^T)` over $\mathbb{F}_2, \mathbb{F}_3, \mathbb{F}_5$ ($n = 2, 3, 4$).
- **Theorem 2 ($d \ge 3$ sharp intractability):** Complete deterministic polynomial-time chain `Multi-3-SAT -> escape MAX-3SAT -> GJS76 MAX-2SAT -> simple MAX-CUT H_0 -> multigraph G -> torus-diagonal-tap digraph D -> uniform \ell-subdivision D^{(\ell)} + symmetric two-monotone router -> unit-triangular {0,1}-matrices B_0, ..., B_{d-1}` + Exact Monotone Pivot Lemma (Lemma 5.1) + universal $\mathsf{coNP}$-hardness over every field simultaneously ($d = 3$ and every fixed $d \ge 3$, $A_1 = I_N$, $\det(A_i) = 1$, $\{0, 1\}$-entries, $\alpha^* > 1$ field-independent) + $\mathsf{FP}^{\mathsf{NP}[O(\log n)]}$-completeness over $\mathbb{F}_q$ + upper bounds over $\mathbb{R}, \mathbb{C}, \mathbb{Q}$. Independently verified $n = 2$ routers across all $4$ pairs in $S_2 \times S_2$ (`INDEP_FG1411_CHECKS=PASS`).
- **Target `verify.py` (R2 run, zero-float AST-verified):**
  - Command: `.venv/bin/python -B -W error -u targets/forbes-guruswami-1411.7455-dimension-expanders/verify.py`
  - Exit code: `0`
  - Raw stdout:
    `PASS: ALL_CHECKS_PASSED (zero-float AST, d=2 exact formula 142 pencils + F3/F5 field-dep, d=3/4 monotone pivot 13 exhaustive checks, Section 1 GJS76/MaxCut exact, Section 2 G-gap exact, Section 3 torus-tap + D bijections, Section 4 subdivision + 16 routers, parameters m=4..60)`

---

## Scope & Caveats Confirmed Accurate

- Completely resolves **Open Question 5** (`arXiv:1411.7455` L971; *APPROX/RANDOM 2015* §5 p. 812).
- Explicitly disclaims Open Question 4 (explicit lossless dimension expanders), $\forall\mathbb{R}$-completeness over $\mathbb{R}$ for $d \ge 3$, and general decidability over $\mathbb{Q}$ for $d \ge 3$; not externally peer-reviewed or Lean-formalized.
