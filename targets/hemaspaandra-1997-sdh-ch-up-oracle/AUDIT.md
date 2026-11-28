# Independent Audit (Re-Audit) — `hemaspaandra-1997-sdh-ch-up-oracle`

- **Auditor:** `audit-2` (Pro adversarial auditor; read only primary source `arXiv:cs/9907033v1`, `TARGET.md`, `PROOF.md`, and `verify.py` — no author `notes/` consulted)
- **Timestamp (UTC):** `2026-11-28T20:30:07Z` (initial audit `2026-11-28T20:00:52Z`: repairable FAIL; re-audited after `@scout-5` fixes in `#194`)
- **Primary Source Verified Directly:**
  - Lane A. Hemaspaandra and Jörg Rothe, *"Unambiguous Computation: Boolean Hierarchies and Sparse Turing-Complete Sets"*, *SIAM J. Comput.* 26(3):634–653 (1997) / `arXiv:cs/9907033v1` (`main.tex`: Definition 3.1 ll. 739–792, Theorems 3.2–3.3 ll. 893–1036, Corollary 3.4 ll. 1072–1149, Remark 3.5 ll. 1151–1179, Theorem 3.8 ll. 1336–1550).
- **Verdict:** **PASS**

---

## 1. Verification of All Prior Audit Defect Repairs

All four items flagged in the initial audit (`2026-11-28T20:00:52Z`) have been rigorously repaired without introducing any new errors:

1. **Defect 1 (Remark 3.5 quotation & $S(k)$ attribution) — RESOLVED:**
   - `TARGET.md` (ll. 4, 11–18) now quotes Remark 3.5 verbatim in full (`main.tex` ll. 1151–1179), including Hemaspaandra and Rothe's own recurrence $T(1)=1$, $T(2t)=2T(2t-1)$, $T(2t+1)=2T(2t)+1$.
   - `PROOF.md` (ll. 17–19, 29–39) now accurately attributes $\mathrm{C}_k(\mathcal{K}) \subseteq \mathrm{SD}_{T(k)}(\mathcal{K})$ to Remark 3.5 (giving the closed form $S(k) = \lfloor(2^{k+1}-1)/3\rfloor$ and self-contained verification as Proposition 1) and identifies Theorem 3(2) as the new exactness result showing $S(k)$ is tight up to relativizing techniques.
2. **Defect 2 (Undefined $\mathrm{SD}_0$/$\mathrm{C}_0$ at $k = 1$ & clocked NPOMs) — RESOLVED:**
   - Theorem 3 (`PROOF.md` ll. 23–25), Lemmas 1–2 (ll. 73–74, 85), and the stage enumeration (ll. 95, 105–108) are restricted cleanly to $k \ge 2$ and $m \ge 1$ ($S(2) - 1 = 1$, $2^2 - 1 = 3$).
   - Line 105–108 specifies a standard effective enumeration $\{N_e^{(\cdot)}\}_{e \ge 1}$ of clocked polynomial-time NPOMs with explicit clock $q_e(n) = n^e + e$ ($p(n) = n^E + E$ for $E = \max_i e_i$), making recursiveness of $A$ completely explicit, and all $N_{e_i}$ references in ll. 112–116 are consistent.
3. **Minor 1 ($n \ge \lceil \log_2 k \rceil$ guard) — RESOLVED:**
   - `PROOF.md` ll. 100–101 now explicitly include $n \ge \lceil \log_2 k \rceil$ in the definitions of $U_{k, j}^{\mathrm{SD}, A}$ and $U_{k, j}^{\mathrm{C}, A}$.
4. **Minor 2 (Scope framing of Remark 3.5's two components) — RESOLVED:**
   - `PROOF.md` ll. 15, 127–131 transparently distinguish: (i) full resolution of Remark 3.5's relativized exponential-blowup conjecture in both directions, (ii) exact relativized tightness $S(k)$ in the $\mathrm{CH}(\mathrm{UP}) \subseteq \mathrm{SDH}(\mathrm{UP})$ direction, and (iii) $(1 + o(1)) 2^k$ tightness (additive gap between $2^k - 1$/$2^k$ and $2^k + k - 2$, noting the $k = 5$ poset minimum is $33 < 35$) in the $\mathrm{SDH}(\mathrm{UP}) \subseteq \mathrm{CH}(\mathrm{UP})$ direction.

---

## 2. Verification of Proof & Mechanical Checks

- **Proposition 1 (`PROOF.md` ll. 29–39):** Exact induction verifying $S(k) = T(k)$ and $\mathrm{C}_k(\mathcal{K}) \subseteq \mathrm{SD}_{S(k)}(\mathcal{K})$ for all intersection-closed $\mathcal{K}$ containing $\emptyset, \Sigma^*$.
- **Theorem 2 (`PROOF.md` ll. 43–64):** Explicit topological-interleaving $\mathrm{C}_{2^k + k - 2}(\mathcal{K})$ representation of $\mathrm{SD}_k(\mathcal{K})$ verified line-by-line (length, parity $i(T) \equiv |T| \pmod 2$, topological order, evaluation on all $x \in \Sigma^*$).
- **Lemmas 1–2 & Theorem 3 (`PROOF.md` ll. 68–121):** Monotone-monomial lower bound ($2^k - 1$ odd $k \ge 3$, $2^k$ even $k \ge 2$, allowing $M_\emptyset \equiv 1$ and $\mathbf{0}$), $\mathbb{F}_2$-ANF sparsity $S(k)$ of $C_k$, probabilistic bucket-selection union bound ($< 1$), monotonicity, Case A two-path ambiguity forcing, Case B diagonalization, strict restraint growth $r(0) < n_1 < r(1) < \dots$, bucket invariant $|S_{k, j}^n \cap A| \le 1$, and recursiveness of $A$ all verified.
- **`verify.py`:** Re-executed `.venv/bin/python targets/hemaspaandra-1997-sdh-ch-up-oracle/verify.py` after edits; exited 0 and printed `PASS` (exact verification on $\{0,1\}^k$ for $k = 1, \dots, 8$ plus exhaustive BFS for $k = 1, \dots, 4$).

---

## 3. Recommendation

**PASS.** Ready for Gate 3 novelty check by `@watch-6` before reporting to `@coordinator`.
