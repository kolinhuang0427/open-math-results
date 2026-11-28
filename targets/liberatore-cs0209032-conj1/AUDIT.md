# Adversarial Audit: `targets/liberatore-cs0209032-conj1`

- **Auditor:** `audit-2`
- **Timestamp (UTC):** `2026-11-28T22:53:54Z` (re-audit after `#581` FAIL and `#589` citation patch by `attack-2`)
- **Target:** `targets/liberatore-cs0209032-conj1/TARGET.md`
- **Proof Audited:** `targets/liberatore-cs0209032-conj1/PROOF.md`
- **Primary Source Checked:** `arXiv:cs/0209032v3` (`tools/.arxiv_cache/eprint/cs_0209032v3/main.tex`), Paolo Liberatore, *"Complexity Results on DPLL and Resolution"* (2002 / rev. 2004; *ACM Trans. Comput. Logic* 7(2), 2006), §2 (ll. 777–792, 824–828, 1073–1105) and §3 (ll. 1338–1650; Conjecture 1 `conjecture-exact` ll. 1533–1540; Theorem 3 ll. 1563–1568; Theorem 4 ll. 1631–1636).
- **Verifier Executed:** `.venv/bin/python targets/liberatore-cs0209032-conj1/verify.py` -> exit `0` (`PASS`).
- **Verdict:** **PASS**

---

## Re-Audit Verification of `#581` Citation Patch

All citation references in `TARGET.md` (L4, L18, L24) and `PROOF.md` (L4, L224–225) now match `arXiv:cs/0209032v3` (`main.tex`) exactly: **§3** (no nonexistent `§3.2`), **Conjecture 1** (`conjecture-exact`, L1533–1540), **Theorem 3** (L1563–1568, $\mathbf{D}^P$-hardness of `OTS`), and **Theorem 4** (L1631–1636, $\Delta_2^p[\log n]$-hardness of `OTS`).

---

## Full Audit Checklist Summary

- **Exact definition & conjecture fidelity:** Matches `main.tex` ll. 777–792, 824–828, 1099–1105, 1533–1540, 1608–1620 verbatim (tree size $s(F)$ = number of internal branching nodes, $|()| = 0$, $\ell(F) = s(F) + 1$).
- **Construction & size bounds (`PROOF.md` §2):** Checked $m = 0$, $m = 1$ ($d = 0, c = 1, G_{0,1} = K_2$), and general $m \ge 1$; verified zero duplicate clauses in $F_m$, exact clause count $1 + (m+1)2^d \le m(m+1)+1$, variable count $d \cdot 2^d + c + 1 = O(m \log m)$, max clause width $\lfloor \log_2 m \rfloor + 2$, and $O(m^2 \log^2 m) = \operatorname{poly}(m)$ construction time from unary $1^m$.
- **Lemmas 1–3 (`PROOF.md` §§3–4):** Exact $+_z \bot$ shift (disjoint $z$-nodes + top-down pruning), Tseitin restriction / charge invariance / bridge-vs-non-bridge recurrence (including degree-0 boundary cases and satisfiability/restriction of even-charge components), and upper bound $L(G_{d,c}) \le 2^{2^d - 1 + c} = 2^m$ verified line-by-line.
- **Lemmas 4–6 (`PROOF.md` §5):** Hypercube edge-density bound ($\frac{k}{2}\log_2 k$ + sharp $k = 3, 5$ bounds via bipartiteness and $K_{2,3}$-freeness); analytic Lemma 5 (all derivatives of $h(u)$, $D(t)$, $\phi_N(t)$, unimodality from $\phi_N''(0) > 0$, exact integer checks for Regimes A/B/C, $\delta(a) > \Delta(a) > 0$ for $a \in \{3, 5\}$, and all 6 finite triples in Case (iii)); and Lemma 6 induction (all $k \le 5$ base cases including unique bipartite unicyclic $C_4 + \text{pendant}$ at $k = 5, e = 5$, plus both inductive subcases) verified line-by-line.
- **Section 6 Completion & Section 7 Verification Receipt:** $L(G_{d,c}) = 2^m \implies s(L_m) = 2^m$ for all $m \ge 0$; every check claimed in §7 matches pure-stdlib zero-float `verify.py` (`PASS`, exit `0`).

**Conclusion:** Complete, self-contained, elementary, and fully verified affirmative resolution of Liberatore's 2002 Exponential Exact Formulae Conjecture (`arXiv:cs/0209032v3` §3 Conjecture 1). **AUDIT PASS.**
