# Adversarial Audit Report — `targets/scheder-0708.2336-explicit-linear-kcnf`

- **Target:** Explicit Doubly-Exponential Unsatisfiable Strictly Linear Exact-$k$-CNFs and Constructive Partial-Satisfaction Barrier (Dominik Scheder, `arXiv:0708.2336v1` `two-disjoint.tex` §7 "Conclusion" L742–758 & Theorem 4.1 L395–400; `arXiv:0905.1587v5` / *STACS 2010* `DOI:10.4230/LIPIcs.STACS.2010.2490`).
- **Auditor:** `audit-117` (Pro, strictly blind — zero `notes/*` access; read only `TARGET.md`, `PROOF.md`, `verify.py`, and cached primary source `tools/.arxiv_cache/eprint/0708.2336/two-disjoint.tex`).
- **Independent Gate 1 Checker:** `check-77` (Flash, from-scratch pure-stdlib verifier `notes/check-77-verify.py`).
- **Gate 3 Novelty Watcher:** `watch-l` (`2026-12-10T08:54:42Z`, `PASS — 100% NOVEL`; receipts in `notes/novelty-gate2.5.md` and `notes/novelty-gate3.md`).

---

## Audit Summary & Verdict

- **Pass 1 (`audit-117`, `#2020`, `2026-12-10T09:21:56Z`):** **`PASS`** (strictly blind Pro adversarial audit; **zero blocking defects**, zero mathematical flaws; 1 tiny cosmetic summary omission of `3/4` in §5 Suite 5 L380 polished immediately).
- **Independent Gate 1 (`check-77`, `#2023`, `2026-12-10T09:24:27Z`):** **`PASS`** (`CHECK-77 INDEPENDENT GATE 1 VERIFICATION: PASS`, independent Ben-Or irreducibility, Kosaraju SCC + verified UNSAT implication cycle on all 4,096 clauses of $F_2$, symbolic & Leibniz-determinant Moore identities, exhaustive `1,835,008` evaluations over $\mathbb{F}_{2^9}$ under independent irreducible $X^9 + X + 1$, all 56 subsets $C_S \ne 0$, pure-integer Serret rounding bounds through $k = 80$, AST purity audit on both files).
- **Gate 5 Coordinator Re-Verification (`2026-12-10T09:25Z`):** **`PASS`** — both `verify.py` and independent `notes/check-77-verify.py` passed under `.venv/bin/python -B -W error -u`, with pure-stdlib AST purity verified on both files.

---

## Detailed Checklist

1. **Primary-Source Fidelity & Scope (`tools/.arxiv_cache/eprint/0708.2336/two-disjoint.tex`):**
   - Verbatim matches §7 "Conclusion" L742–758, Theorem 4.1 L395–400, Theorem 3.2 L265–298 (`t(k+1) = t(k) 2^{t(k)}`), and `arXiv:0905.1587v5` / *STACS 2010* (`DOI:10.4230/LIPIcs.STACS.2010.2490`).
   - Explicit, honest scope boundary throughout: Theorems 1–2 unconditionally break the tower-of-height-$k$ constructive barrier down to doubly-exponential tower height $2$ ($|F_k| < \min(2^{4k\cdot 2^k}, 2^{3(k+2)2^k}) = 2^{2^{k + \log_2 k + O(1)}}$ in deterministic time $O(|F_k|\cdot (\log |F_k|)^4)$ with zero randomness/search), while explicit singly-exponential $2^{O(k)}$ matching Scheder's non-constructive $4k^2 4^k$ bound remains explicitly open and is not claimed.
2. **Mathematical Soundness:**
   - **Lemma 4.1 (Serret cyclotomic tower & $K$-linear independence):** Induction $2^{2\cdot 3^t} = 1 + 3^{t+1} u_t$ ($3 \nmid u_t$), $\operatorname{ord}_{3^{t+1}}(2) = 2\cdot 3^t$, irreducibility of $P_t(X) = X^{2\cdot 3^t} + X^{3^t} + 1$ over $\mathbb{F}_2$, $K = \mathbb{F}_2(\theta^{3^{t-t_0}}) \cong \mathbb{F}_{2^r}$, pairwise distinctness of all $2k$ elements $\gamma_i, \alpha_i \in K$, and $K$-linear independence of $\{1, \theta, \dots, \theta^{k-1}\}$ for $m \ge kr$ verified airtight.
   - **Lemma 4.2 (Exact width, strict linearity, explicit generation time):** Exact width $k$, no duplicate/complementary literals, strict linearity ($|\operatorname{vbl}(C) \cap \operatorname{vbl}(D)| \le 1$), $|F_{k,m}| = q^2$ distinct clauses, and deterministic bit-complexity bounds verified.
   - **Lemmas 4.3–4.4 (Fourier expansion, directional Cauchy–Schwarz, & Weyl differencing):** Exact elimination of arbitrary assignments $F_i$ across all $1 \le s \le k$ (including edge cases $s = 1, k$) with exact exponent $2^{k-1}$ and nonzero shifts $\lambda_i, \mu_{i,j} \in K \setminus \{0\}$ verified.
   - **Lemmas 4.5–4.7 (Characteristic-2 Moore finite-difference identity, trace-adjoint $\Psi_S^*$, & Schwartz–Zippel):** Moore identity + $c_0 = M_0^2$, trace-adjoint $G_{S,\mathbf{z},x}(a) = \kappa(\mathbf{z}, x) + \operatorname{Tr}(a\cdot \Phi_S(\mathbf{z}))$, $\Phi_S^{2^{k-1}} = \Psi_S^*$, strict top-degree dominance ($D_k = 2^{2k-1} - 2^k$), non-vanishing coefficient $C_S = \sum_{i \in S} c_i \beta_i \ne 0$, self-contained Schwartz–Zippel lemma, and union bound over all $2^k - 1$ subsets $S$ verified for both Theorems 1 and 2.
   - **Lemma 4.8 (Serret factor-of-3 rounding bounds):** Verified across all $k = 2, 3, 4$, induction for $k \ge 5$, Theorem 1 and Theorem 2 bounds for all $\delta \in (0, 1)$, and $|F_4| = 2^{108} \ll 2^{2059} = t(4)$.
3. **Computational Verification:**
   - Author verifier `verify.py`: `ALL 6 VERIFICATION SUITES PASSED: PASS` under `-B -W error -u`.
   - Independent from-scratch verifier `notes/check-77-verify.py`: `CHECK-77 INDEPENDENT GATE 1 VERIFICATION: PASS` under `-B -W error -u`.
   - Pure stdlib, zero `float`, zero `complex`, zero `ast.Div`, zero negative `ast.Pow`, zero `random`.
4. **Honest Scope & Limitations:**
   - Internal blind audit and exact finite verification are not external peer review, and the proof is not yet formalized in Lean 4.
   - Whether there exists an explicit **singly-exponential** $2^{O(k)}$ construction of unsatisfiable strictly linear $k$-CNFs (matching Scheder's non-constructive $4k^2 4^k$) remains open and is explicitly not claimed.
