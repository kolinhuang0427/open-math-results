# Blind Adversarial Audit Report: `targets/stahlke-1405.5254-nc-lovasz/`

- **Auditor:** `@audit-2`
- **Audit UTC:** `2026-12-12T04:25Z`
- **Verdict:** **PASS** (0 blocking defects)
- **Files Audited (strictly blind):** Primary source `arXiv:1405.5254v2` (`opspc_hom.tex` L560–595, L3140–3205), `TARGET.md`, `PROOF.md`, `verify.py`, and Gate 2 receipt `notes/novelty-gate2.md`. Author/check scratch notes in `notes/` were **not** read.

---

## 1. Primary-Source Fidelity (`arXiv:1405.5254v2` / *IEEE TIT* 2016, Dan Stahlke)

- Verified verbatim against `opspc_hom.tex`:
  - Trace-free non-commutative graph definition ($S = S^\dagger \subseteq \mathcal{L}(\mathbb{C}^n)$, $\operatorname{tr}(A) = 0$ for all $A \in S$, `L568–586`).
  - Automorphism group $\mathrm{Aut}(S) = \{U \text{ unitary} : U S U^\dagger = S\}$ and vertex-transitivity (commutant $\mathbb{C} I_n$, `L3147–3153`).
  - Hamiltonian path definition ($|\psi_i\rangle\langle\psi_{i+1}| \in S$ for $i = 1, \dots, n - 1$ with nonzero $|\psi_i\rangle$) and the explicit open question (`L3155–3159`): *"Does the Lovász conjecture generalize? That is to say, does every connected trace-free vertex transitive non-commutative graph have a Hamiltonian path?"*
  - *(Tiny non-blocking note: `PROOF.md` L30 cites `L3193` of `opspc_hom.tex`, which is a `%`-commented remark in the arXiv TeX source rather than rendered PDF text.)*

---

## 2. Adversarial Line-by-Line Proof Audit

- **Part 1 (Trace-free non-commutative graph, L36–41):** $S_n = \mathfrak{so}(n, \mathbb{C}) = \{A \in M_n(\mathbb{C}) : A^T = -A\}$ is a $\binom{n}{2}$-dimensional $\mathbb{C}$-linear subspace satisfying $(A^\dagger)^T = \bar{A} = -A^\dagger$ ($S_n^\dagger = S_n$) and $A_{aa} = 0$ ($\operatorname{tr}(A) = 0$). Exact.
- **Part 2 (Vertex-transitivity, L43–53):** Every $R \in \mathrm{SO}(n)$ satisfies $R^\dagger = R^T$ and $(RAR^T)^T = -RAR^T$, so $\mathrm{SO}(n) \subseteq \mathrm{Aut}(S_n)$. For $n \ge 3$, two-coordinate sign flips $D_{a,c} = I_n - 2E_{aa} - 2E_{cc} \in \mathrm{SO}(n)$ force all off-diagonal entries $\rho_{ab} = 0$, and the signed cyclic shift $P' \in \mathrm{SO}(n)$ ($\det P' = (-1)^{n-1}(-1)^{n-1} = +1$) forces all diagonal entries equal, so $\rho \in \mathbb{C} I_n$. Airtight.
- **Part 3 (Connectedness and diameter $2$, L55–89):**
  - Identity (1): $\Phi_{S_n}(X) = \sum_{a<b} L_{ab} X L_{ab}^\dagger = \operatorname{tr}(X) I_n - X^T$ hand-verified entrywise.
  - **(a) Algebraic / bicommutant connectedness:** $L_{ac} L_{cb} = E_{ab}$ ($c \notin \{a, b\}$) and $-L_{ab}^2 = E_{aa} + E_{bb}$ yield $S_n^2 = M_n(\mathbb{C})$, hence $S_n' = \mathbb{C} I_n$, $S_n'' = M_n(\mathbb{C})$, and $\operatorname{diam}(S_n) = 2$ (since $1 + \binom{n}{2} < n^2$ for $n \ge 3$). Exact.
  - **(b) Projection / Weaver connectedness:** For every rank-$r$ orthogonal projection $P$ ($1 \le r \le n - 1$), $\sum_{a<b}\|(I_n - P) L_{ab} P\|_F^2 = r(n - r) - \operatorname{tr}((I_n - P) P^T) \ge k(n - k - 1) \ge n - 2 \ge 1$ ($k = \min(r, n - r)$), so $P S_n (I_n - P) \ne \{0\}$. Exact.
  - **(c) CP-map primitivity:** $\Phi_{S_n}^2(\rho) = (n - 2)\operatorname{tr}(\rho) I_n + \rho > 0$ for all nonzero $\rho \ge 0$ and $n \ge 3$. Exact.
  - **(d) Quantum adjacency operator $A_n = \frac{n}{2}\Phi_{S_n}$ on $(M_n(\mathbb{C}), n\operatorname{tr})$:** Hand-verified $m^*(E_{ad}) = \frac{1}{n}\sum_b E_{ab} \otimes E_{bd}$, $*$-preservation, KMS-symmetry, Schur-idempotence $A_n \bullet A_n = A_n$, irreflexivity $A_n \bullet \mathrm{id} = 0$, regularity $A_n(I_n) = \frac{n(n-1)}{2} I_n$, and connectedness ($L_p A_n = A_n L_p \implies \operatorname{tr}((I_n - p)\Phi_{S_n}(p)) = 0 \implies p \in \{0, I_n\}$). Exact.
- **Part 4 (No Hamiltonian path / no rank-$1$ operator, L90–93):** If $a b^T = -b a^T$ with $a, b \ne 0$, picking $b_j \ne 0$ gives $a = \lambda b$ ($\lambda = -a_j/b_j \ne 0$) and $2\lambda b_j^2 = 0$, contradiction. Hence no nonzero rank-$1$ operator $|\psi_1\rangle\langle\psi_2|$ lies in $S_n$. Airtight.

---

## 3. Computational Verification, Gate 2 Novelty, & Scope

- **Direct Re-Run of `verify.py`:** `.venv/bin/python -B -W error -u targets/stahlke-1405.5254-nc-lovasz/verify.py` exited with code `0` (exact `Fraction` / Gaussian rational $\mathbb{Q}[i]$, zero floats), printing `PASS` across $n = 3, 4, 5, 6$ (commutant rank $n^2 - 1$, $S_n^2$ rank $n^2$, $\Phi_{S_n}$ & $\Phi_{S_n}^2$, MRV $A_n$ idempotence/irreflexivity/regularity, all $2^n - 2$ coordinate projections, and 200 random $\mathfrak{so}(n, \mathbb{Q}[i])$ matrices per $n$).
- **Gate 2 Novelty (`notes/novelty-gate2.md`):** Checked `2026-12-12T04:20:44Z–04:22:35Z` by `gate2-1`, verdict **PASS** (live `gh search code`, all 58/58 S2 citers of `10.1109/TIT.2015.2496377` screened, 6/6 closest eprints grepped — including `2605.30730v3`, Sep 2026, which independently confirms `so(3, ℂ)` is connected and vertex-transitive with `Aut ≅ SO(3)` while making 0 mention of Stahlke/Lovász/Hamiltonian paths!).
- **What Is Not Established:** Because `1405.5254v2` does not formally define "connected" for non-commutative graphs, Theorem 1 establishes connectedness under all four standard quantum-graph definitions (and transparently notes that a hypothetical "connected by rank-$1$ operator chains" notion would exclude $S_n$ by definition). Not yet peer-reviewed or formalized in Lean 4.

**Conclusion:** Complete, elementary, 100% rigorous disproof of Stahlke's non-commutative Lovász conjecture for every $n \ge 3$. Ready for Gate 3 freshness check (`<1h`).
