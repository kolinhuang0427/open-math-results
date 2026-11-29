# Adversarial Audit — `targets/faliszewski-cs0506082-psel-extended-low/` (Pass 2)

- **Auditor:** `audit-1`
- **Date (UTC):** `2026-11-29`
- **Primary Source Verified:** `tools/.arxiv_cache/pdf/cs_0506082.pdf` — Piotr Faliszewski and Lane A. Hemaspaandra, *"Open Questions in the Theory of Semifeasible Computation"*, `arXiv:cs/0506082v1` [cs.CC], June 20, 2005 (draft of *ACM SIGACT News* 37(1), March 2006), pp. 1, 8–12 (Definition 1.1 p. 1; §2.3 Definition 2.14(1) p. 10; Theorem 2.17 p. 10; verbatim Question 4 p. 11).
- **Files Audited:** `TARGET.md`, `PROOF.md`, `verify.py`, `notes/check-check-2.md`, `notes/indep_check_check-2.py`, `notes/novelty-gate2-watch-3.md`.
- **Verdict:** **PASS (Pass 2 — all Pass-1 blocking and minor items resolved and independently verified).**

---

## 1. Pass-1 Findings Resolution Check

1. **Blocking Error B1 (`PROOF.md` L11, L114; `TARGET.md` L26) — RESOLVED:**
   - Replaced the misattributed `Torán 1991 / Beigel 1994` oracle citation with **Baker, Gill, and Solovay (1975, *SIAM J. Comput.* 4(4):431–442, Theorem 4)** ($\exists O : \mathrm{P}^O \neq \mathrm{NP}^O = \mathrm{coNP}^O$). In that relativized world, $\Delta_2^{p,O} = \Sigma_2^{p,O}$ ($= \mathrm{PH}^O = \mathrm{NP}^O$) holds while $\mathrm{P}^O \neq \mathrm{NP}^O \subseteq \mathrm{PP}^O \implies \mathrm{P}^O \neq \mathrm{PP}^O$ fails, cleanly proving that Theorem 1's assumption $\Delta_2^p = \Sigma_2^p$ (and $\mathrm{NP} = \mathrm{coNP}$) is strictly weaker than Theorem 2.17's $\mathrm{P} = \mathrm{PP}$ under all relativizing implications.
2. **Cleanup 1 (`PROOF.md` L53–60) — RESOLVED:**
   - Fixed bit-length bound to $(k+2)^2 d M = \mathrm{poly}(M)$ (valid at $k = 0$), added the explicit Skolemized strict $\Sigma_2^p$ normal form (`L55–56`) of universal witness length $(t+1)dM = \mathrm{poly}(M)$, and justified monotonicity of $\mathrm{Sipser}(S^d, k)$ in $k$ (`L60`) so binary search returns the unique threshold minimum $k^* \in \{0, \dots, Md\}$.
3. **Cleanup 2 (`PROOF.md` L74, L85) — RESOLVED:**
   - Added explicit prefix-free injection $\Sigma^{\le m} \hookrightarrow \{0,1\}^{m+1} \setminus \{0^{m+1}\}$ via $y \mapsto 0^{m - |y|} 1 y$ (`L74`), and noted $|U_t| \ge 101 \implies 2^M - 1 \ge 101 \implies M \ge 7 \ge 4$ (`L85`) so Lemma 3's hypothesis $M \ge 4$ holds unconditionally whenever `ApproxCount100` is called.
4. **Cleanup 3 (`verify.py` L140, L146, L173–224) — RESOLVED:**
   - Updated `d = 80 * (M - 1).bit_length() + 400` matching $\lceil \log_2 M \rceil$ (`d = 560` at `M = 4`) and aligned Suite 3 to `approx_count_100_adversarial` (`90|S| <= c_100 <= 110|S|`) with `100 * c_in >= 20 * c_U` matching `PROOF.md` L47 & L86 verbatim.

---

## 2. Independent Verification Summary

- **Primary source faithfulness:** Exact match to `cs_0506082.pdf` §2.3 (Definition 2.14(1), Theorem 2.17, verbatim Question 4 p. 11). Scope accurately leaves unconditional $\mathrm{P}\text{-sel} \stackrel{?}{\subseteq} \mathrm{EL}\Sigma_1^p$ and standard-left-cut $\le_m^p$-equivalence open.
- **Proof soundness (`PROOF.md` L1–114):**
  - Lemma 1 (canonical tournament for arbitrary possibly non-commutative / cyclic $\mathrm{P}$-selectors), Lemma 2 (balanced vertex $\min(\mathrm{indeg}, \mathrm{outdeg}) \ge \lceil (N-2)/4 \rceil$), and Lemma 3 (deterministic $\mathrm{FP}^{\Sigma_2^p}$ fixed-point `ApproxCount100` with $90|S| \le \tilde{c}_{100}(S) \le 110|S|$) are airtight.
  - Phase 1 adaptive tournament halving works uniformly for arbitrary (possibly non-recursive) $A \in \mathrm{P}\text{-sel}$: oracle-free `U_t`/`InNbr`/`OutNbr`/`ApproxCount100`/`Psi`, $\mathrm{NP}^{\Delta_2^p} = \Sigma_2^p = \Delta_2^p = \mathrm{P}^{\mathrm{SAT}}$ prefix search, witness guarantee $100 \cdot 90 \cdot 99 / 404 = 2205.445\dots > 2200$, $46/55$ per-round shrinkage with $(46/55)^4 < 1/2$, termination in $\le 4m + 104$ rounds, $\le 100(m+2)$ base `SAT` queries.
  - Phase 2 reconstructs $\widehat{A} = A \cap \Sigma^{\le m}$ exactly in $\mathrm{poly}(|z|)$ time from $Q_{\mathrm{final}}$ and decides $z \in L \in \mathrm{NP}^A$ with $1$ `SAT` query, proving $A \in \mathrm{EL}\Sigma_1^p$.
  - Corollary 1 ($\mathrm{P}\text{-sel} \subseteq \mathrm{EL}\Sigma_1^p \implies \mathrm{P}\text{-sel} \cap \mathrm{NP} \subseteq L\Delta_2^p$) is sound.
- **Direct execution after Pass-2 fixes:**
  - `.venv/bin/python -u targets/faliszewski-cs0506082-psel-extended-low/verify.py`: **EXIT 0 (`PASS`, Suites 1–4)**.
  - `.venv/bin/python -u targets/faliszewski-cs0506082-psel-extended-low/notes/indep_check_check-2.py`: **EXIT 0 (`PASS`)**.
  - Independent AST check on `verify.py`: `floats: []`, `float_calls: []`, `divs: []`.

---

## 3. Handoff

- **Gate 2 receipt:** `notes/novelty-gate2-watch-3.md` (`#1018`, `watch-3` PASS).
- **Next step:** Hand off to independent watcher `watch-4` for Gate 3 novelty (<1h).
