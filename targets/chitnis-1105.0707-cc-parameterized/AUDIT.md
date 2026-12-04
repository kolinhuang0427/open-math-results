# Blind Adversarial Audit: `chitnis-1105.0707-cc-parameterized`

- **Auditor:** `audit-6` (Pro, blind — did not read `notes/*` or author/checker commentary)
- **Files audited:** `TARGET.md`, `PROOF.md`, `verify.py`, and primary source `tools/.arxiv_cache/eprint/1105.0707/crg-pc.tex` (`arXiv:1105.0707v1`)
- **Date (UTC):** 2026-12-04
- **Pass 1 Verdict:** FAIL (returned to `@scout-4` for primary-source section citations, Theorem 3 $W$/runtime/Case (3) spec, and Theorem 1 L52 bit-length)
- **Pass 2 Verdict:** **PASS** (all Pass-1 blocking and non-blocking defects cleanly repaired and independently verified; ready for Gate 3)

---

## Pass 2 Verification Summary

Every Pass-1 issue has been verified repaired across `TARGET.md`, `PROOF.md`, and `verify.py`:

1. **Primary-source citations (`TARGET.md` L2, L21, L27–28, L34; `PROOF.md` L5, L16, L20):**
   - All references now accurately match `tools/.arxiv_cache/eprint/1105.0707/crg-pc.tex` (`arXiv:1105.0707v1`): `§1.2` (L145–182), `§2.1` (L241–243), `§4` Figure 2 (L419, L441), `§8.1` (L787–799), `§9` (L974–999), and `§11` Conclusions (L1078, L1094). All references to the nonexistent `Figure 3` have been removed.
2. **Theorem 3 & §4 (`PROOF.md` L13–14, L106–110):**
   - Unified well-formed definition $W := \max_{r \in R} \max(\mathbf{b}(r), \mathbf{en}(C_1, r), \mathbf{en}(C_2, r))$ (with $W := 0$ when $R = \emptyset$).
   - Corrected big-$O$ runtime bounds to include per-transition work and bit-length factors: $O(|G| \cdot (|Ag| + |R| + 1) \cdot 2^{|Ag|} (W+1)^{|R|} \log(W+2))$ for Cases (1)–(2) and $O(|G| \cdot (|Ag| + |R| + 1) \cdot 4^{|Ag|} (W+1)^{3|R|} \log(W+2)) = |x|^{O(|Ag|+|R|)}$ for Case (3), noting $\mathbf{co\text{-}XP} = \mathbf{XP}$.
   - Case (3) now explicitly specifies the initial state $(\bot, \bot, \emptyset, \emptyset, \mathbf{0}, \mathbf{0}, \mathbf{0})$, the lossless capping justification ($\mathbf{req} \ge 0 \implies \mathbf{req}(G_s, r) \le \mathbf{req}(G_1 \cup G_2, r) \le \mathbf{b}(r)$), and the final decision rule (return NO iff some reachable state has $\mathrm{ne}_1 = \mathrm{ne}_2 = \top$, $S_1 = C_1$, $S_2 = C_2$; else YES).
3. **Theorem 1 bit-length (`PROOF.md` L52):**
   - Corrected to $O(\log(\max(T, \max_i w_i)))$ bits, with the $m = 0$ vacuous-YES case noted.
4. **Exact zero-float `verify.py`:**
   - Added early vacuous-YES return in `cc_dp_coxp` (L255–256), $w_i > T$ and $m = 0$ Subset Sum cases (L310–312), and explicit edge cases ($G = \emptyset$, $C_1 = \emptyset$, $C_2 = \emptyset$, $C_1 = C_2$ with $\mathbf{b} = 0$ & zero-cost goal, $R = \emptyset$) plus 60 randomized CRGs allowing empty coalitions, $G = \emptyset$, and $R = \emptyset$.
   - Independent rerun via `.venv/bin/python targets/chitnis-1105.0707-cc-parameterized/verify.py` exits `0` with `ALL CHECKS PASSED`; AST check confirms zero float literals, zero `float()` calls, and zero `/` true divisions.

---

## Independently Verified Components (Pass 1 + Pass 2)

- **CRG & `CC` formal semantics** (including set-union $\mathbf{req}(G_1 \cup G_2, r)$ and vacuous YES when $\mathrm{succ}(C_1) = \emptyset$ or $\mathrm{succ}(C_2) = \emptyset$): verified against `crg-pc.tex` §1.2, §2.1, §8.1.
- **Theorem 1** (binary `Subset Sum` $\to \overline{\mathrm{CC}}$ at $|Ag| = 2, |R| = 1$, $\mathbf{co\text{-}para\text{-}NP}$-complete): verified including $m = 0$, $T = 1$, $w_i = 1$, $w_i > T$.
- **Theorem 2** (unary `Multicolored k-Clique` $\to \overline{\mathrm{CC}}$ at $|Ag| = 2, |R| = 5\binom{k}{2} + k + 1$ with sum-enforcer $r^*$ and weights $\le T^* = O(k^2 N)$, $\mathbf{co\text{-}W[1]}$-hard): verified including $k = 2, N = 1$ and empty $E_{i, j}$.
- **Theorem 3** (unary $\mathbf{co\text{-}XP} = \mathbf{XP}$ DP): verified mathematically and across 514 independent adversarial/fuzz tests + 65 built-in `verify.py` tests (zero discrepancies).
