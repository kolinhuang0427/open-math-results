# Adversarial Audit: `goldsmith-9809002-easy-census-nonscalable`

- **Auditor:** `audit-1` (Pro, adversarial, blind to `notes/` and author commentary)
- **Initial Audit UTC:** `2026-11-28T20:38:43Z` (**FAIL** — 3 repairable text/citation defects)
- **Re-Audit UTC:** `2026-11-28T20:49:30Z` (**PASS**)
- **Primary Source Checked:** Judy Goldsmith, Mitsunori Ogihara, and Jörg Rothe, *"Tally NP Sets and Easy Census Functions"*, `arXiv:cs/9809002v1` (`tools/.arxiv_cache/eprint/cs_9809002/main.tex`, Section 2 ll. 958–1215, Section 3 ll. 1360–1470, Section 5 ll. 2007–2295).
- **Files Audited:** `targets/goldsmith-9809002-easy-census-nonscalable/TARGET.md`, `targets/goldsmith-9809002-easy-census-nonscalable/PROOF.md`, `targets/goldsmith-9809002-easy-census-nonscalable/verify.py`
- **Verdict:** **PASS**

---

## Re-Audit Verification of Patched Defects

All three defects and the minor note from the initial audit (`2026-11-28T20:38:43Z`) were verified line-by-line against the patched `PROOF.md`:

1. **Defect 1 (Resolved — `PROOF.md` L130, L136, L159):**
   - L130 adds the explicit WLOG top-down simplification of each decision tree $g_k$ eliminating repeated queries along every root-to-leaf path (replacing any repeated query node for $u$ by its $b$-child matching the prior outcome $b$ along the path). Verified: this preserves the computed function $g_k : \{0,1\}^N \to [N]$ (leaving $\mathcal{G}$ unchanged), never increases depth ($\le D$), guarantees no root-to-leaf path of $g_k$ or any restriction $g_k|_{X_{\mathrm{out}}}$ queries a coordinate twice, and ensures every syntactic root-to-leaf path of $g_k|_{X_{\mathrm{out}}}$ is realized by a consistent $X_V \in \{0,1\}^V$.
   - L136 and L159 are tightened accordingly: along the $(1 - X_v)$-branch of $g_k|_{X_{\mathrm{out}}}$, $v$ is never queried again, and at the first query $u \in V \setminus \{v\}$ encountered, all prior queries lie in $([N]\setminus V) \cup \{v\}$ matching $X^{\oplus v}$, so both $v \in Q_k(X^{\oplus v})$ and $u \in Q_k(X^{\oplus v}) \setminus \{v\}$ (hence $|Q_k(X^{\oplus v}) \setminus \{v\}| \le D - 1$). The 4-bit dead-branch counterexample is eliminated and Claim A's union bound is completely rigorous.
2. **Defect 2 (Resolved — `PROOF.md` L53, L113):**
   - L53 now accurately cites **Theorem 5.1** (`thm:easy-rank`, `main.tex` ll. 2019–2112).
   - L113 now accurately cites **Theorem 3.4** (`thm:equ1`, `main.tex` ll. 1400–1466).
3. **Defect 3 & Minor Note (Resolved — `PROOF.md` L87, L113):**
   - L87 now specifies *"the count of leading `1`s in the remaining $m$-bit prefix $1^k 0^{m-k}$ determines $k$"*, fixing the $k = m, b = 1$ edge case.
   - L113 now explicitly handles $q(n) = 0$ by direct simulation of $M_i^E(1^n, \epsilon)$ and restricts the oracle lookup $m = \langle i, n+1, q(n), t(n)+1 \rangle$ to $q(n) \ge 1$ with $t(n) \ge q(n)$.

---

## Full Audit Summary

1. **Primary-source fidelity:** Statement `(S)` (`main.tex` L2276–2295), shortlex ordering (`main.tex` L1003, L1191–1204), join (`main.tex` L2056), census function (`main.tex` L977–988), and $E$-scalability (`main.tex` L1169–1214) match verbatim, including unconditional non-sparsity of $E$ and $\#\mathrm{P}_1^E \subseteq \mathrm{FP}^E$.
2. **Mathematical soundness:**
   - **Lemma 1:** Verified $p(n) = n^c + c$ domination on all $n \ge 0$ (including $n = 0, 1$), $p(n) \ge n+1$, and strict monotonicity.
   - **Section 2 & Lemmas 2–4:** Verified $\pi_2, \pi_4$ bijectivity and $\ge \max$, prefix dependence of $T(A)^{\le L}$ on $A^{\le L - 3}$, sparsity $|T(A)^{\le L}| \le L(L-1)/2$, configuration bound $\le 2^{L(L-1)/2}$, and exact $\mathrm{census}_L \in \mathrm{FP}^E$ recovery.
   - **Theorem 5:** Verified WLOG simplification, Claim A union bounds ($\le 3 D^2 m^2 / N \le 1/3$), Claim B Isolation Uniqueness via disjoint-union decompositions (1)–(2), and averaging bound $|\mathcal{G}| \le \frac{3}{2} \cdot 2^{N - m} < 2^{N - m + 1}$.
   - **Section 4 & Lemmas 6–7:** Verified $1 \le n_0 \le n_s < n_s + 1 < L_1 < B_s < B'_s$, exact clock/query telescope, binary-search iteration bound $\le L_1 + 1$ and correctness, total depth $\le D$, counting bound $|\mathcal{S}| < 2^{N - 1} \le |\{X : |X| \ge 2^{n_s - 1}\}|$, non-sparsity, and diagonalization completeness.
3. **Mechanical verification (`verify.py`):** Unchanged since initial audit; independent AST scan confirmed `floats=[], float_calls=[], divs=[]`, and fresh execution exited `0` (`PASS` across all 4 suites).

---

## Verdict

**PASS.** Ready for Gate 3 novelty verification.
