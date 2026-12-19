# Blind Adversarial Audit Report: `targets/lockhart-1605.03564-subgraphdc-npc/`

- **Auditor:** `@audit-2`
- **Audit UTC:** `2026-12-12T04:10Z`
- **Verdict:** **PASS** (0 defects, 0 nits)
- **Files Audited (strictly blind):** Primary source `arXiv:1605.03564v1` (`main.tex` L1090–1135, L1920–2008), `TARGET.md`, `PROOF.md`, `verify.py`, and Gate 2 receipt `notes/novelty-gate2.md`. Author/check scratch notes in `notes/` were **not** read.

---

## 1. Primary-Source Fidelity (`arXiv:1605.03564v1` / *LAA* 619:264–327, 2021, Lockhart–Severini)

- Verified verbatim against `main.tex`:
  - Contribution matrix $C(G_l^{a,b})$ and Lemma `lemma:zerocontribution` (`L1104–1121`), singleton setups and singleton matrices (`L1920–1971`), and the four open problems `SingletonSubsetSum` (`L1928–1932`), `SingletonMatrixSubsetSum` (`L1972–1979`), `SubgraphDC` (`L1985–1989`), and `SubsetPPT` (`L1991–2001`), closed by *"Again, we leave the complexity classification of these decision problems open."* (`L2002`).
  - *(Non-blocking reference note from Gate 2: consider also adding the published journal citation *Linear Algebra and its Applications* 619:264–327, 2021, `DOI:10.1016/j.laa.2021.02.014`, to `TARGET.md`.)*
- **Full Settlement:** Proves `SingletonSubsetSum`, `SingletonMatrixSubsetSum`, and `SubgraphDC` are $\mathsf{NP}$-complete (even on simple square grids $m = n$ with only diagonal edges and no criss-cross pairs), and `SubsetPPT` is $\mathsf{NP}$-hard (and $\mathsf{NP}$-complete on graph-edge states $|\psi_e\rangle = \frac{1}{\sqrt{2}}(|r_1,c_1\rangle - |r_2,c_2\rangle)$).

---

## 2. Adversarial Line-by-Line Proof Audit

- **Lemma 1 (Telescoping Forcing Bundle, L33–95):**
  - **Part 1 (Distinct supports, no criss-crosses):** Verified all $5k - 1$ matrices $A_a, B_a, C_a$ ($1 \le a \le k$), $E_a, F_a$ ($2 \le a \le k$), $G$ are valid singleton matrices whose row/column-type pairs partition into 5 disjoint classes with unique $p$-indices within each class; hence pairwise distinct $2 \times 2$ supports even if some $u_a$ repeat.
  - **Part 2 (Exact forcing):** Independently verified every nonzero contribution across all 7 private-cell families $(p_a, u_a)$, $(u_a, q_a)$, $(p_a, q_a)$ ($a \ge 2$), $(p_a, q_{a-1})$ ($a \ge 2$), $(p_1, q_1)$, $(p_1, q_a)$ ($2 \le a \le k - 1$), and $(p_1, q_k)$: forces $x_M = y \in \{0, 1\}$ uniformly across all $5k - 1$ matrices.
  - **Part 3 (Exact base-grid sum):** Verified bilinear decomposition $A_a + B_a + C_a = (e_{u_a} - e_0)(e_{u_a} - e_0)^T - (e_{p_a} - e_0)(e_{q_a} - e_0)^T$, telescoping sum $\sum_{a=2}^k (E_a + F_a) + G = \sum_{a=1}^k (e_{p_a} - e_0)(e_{q_a} - e_0)^T$, and exact cancellation to $y \sum_{a=1}^k (e_{u_a} - e_0)(e_{u_a} - e_0)^T$ supported solely on $(\{0\} \cup U)^2$. Completely airtight.
- **Theorem 1 (L99–154):**
  - **Part 1 ($\mathsf{NP}$-membership):** Trivial $O(|S|mn)$ check of $R \ne \emptyset$ and $\sum_{M \in R} M = M_0$.
  - **Part 2 (`X3C` reduction):** Linear-size square grid $m = n = 6q + 3t + 1$, $|S| = 14t + 15q - 1$ ($q, t \ge 1$, so $k = 3 \ge 2$ and $k = 3q \ge 3 \ge 2$), globally distinct $2 \times 2$ supports, exact completeness & soundness (entry $(u, u)$ forces $\sum_{j : u \in T_j} y_j = z$, and $R \ne \emptyset$ forces $z = 1$). Completely airtight.
  - **Part 3 (`SubsetPPT` $\mathsf{NP}$-hardness):** Self-contained proof of $\rho_R^{\Gamma_A} \ge 0 \iff \sum_{e \in R} A_e = M_0$ via $\langle \mathbf{1} | \rho_R^{\Gamma_A} | \mathbf{1} \rangle = \langle \mathbf{1} | \rho_R | \mathbf{1} \rangle = 0$ (forcing row sums $= \sum A_e = 0$ on PSD $\rho_R^{\Gamma_A}$) and symmetric diagonal dominance / Gershgorin's circle theorem in the converse. Completely airtight.

---

## 3. Computational Verification, Gate 2 Novelty, & Scope

- **Direct Re-Run of `verify.py`:** `.venv/bin/python -B -W error -u targets/lockhart-1605.03564-subgraphdc-npc/verify.py` exited with code `0` (exact `int`, zero floats), printing `PASS` (exhaustive $2^{14}$ check of Lemma 1 on $k = 2, 3$ both signs, forcing-chain check on $k = 4, 6$, 25 end-to-end `X3C` instances with zero duplicate/criss-cross supports, exact $L^{\Gamma_A}$ row-sum & Gershgorin check, and negative Rayleigh quotient $-2$ on a single diagonal edge).
- **Gate 2 Novelty (`notes/novelty-gate2.md`):** Checked `2026-12-12T04:05:09Z–04:06:00Z` by `gate2-1`, verdict **PASS** (screened all 4/4 S2 citers of *LAA* 619:264–327, 2021 + all 12/12 S2 citers of *PRA* 97, 062340, 2018; 0 prior resolutions found).
- **What Is Not Established:** Leaves Appendix A.1's `Clearability` / `ContributionTableValidity` open (explicitly disclosed in `TARGET.md`), and does not establish $\mathsf{NP}$-membership of unrestricted real/complex-input `SubsetPPT` (only $\mathsf{NP}$-hardness of general `SubsetPPT` and $\mathsf{NP}$-completeness on normalized graph-edge states). Not yet peer-reviewed or formalized in Lean 4.

**Conclusion:** Complete, elementary, 100% rigorous resolution of all four open problems in Appendix A of Lockhart–Severini (`arXiv:1605.03564v1` / *LAA* 2021). Ready for Gate 3 freshness check (`<1h`).
