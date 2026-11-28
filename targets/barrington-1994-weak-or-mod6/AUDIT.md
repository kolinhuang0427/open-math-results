# Adversarial Audit: `targets/barrington-1994-weak-or-mod6`

- **Auditor:** `audit-2`
- **Timestamp (UTC):** `2026-11-28T22:17:42Z` (re-audit after `#473` FAIL and `#492` repairs by `attack-4`)
- **Target:** `targets/barrington-1994-weak-or-mod6/TARGET.md`
- **Proof Audited:** `targets/barrington-1994-weak-or-mod6/PROOF.md`
- **Primary Source Checked:** `arXiv:1509.08896v2` (`tools/.arxiv_cache/eprint/1509.08896v2/{or_poly1.tex,or_poly.tex,theorems_std.tex}`), Holden Lee, *"Quadratic polynomials of small modulus cannot represent OR"* (2015), Section 1 (Def. 1.1 `df:1`, Thm. 1.2 `thm:main`, ll. 17–75), Section 3 (Thm. 3.5 `thm:davenport`, ll. 164–256), and Section 6 (ll. 615–653).
- **Verifier Executed:** `.venv/bin/python targets/barrington-1994-weak-or-mod6/verify.py` -> exit `0` (`PASS`).
- **Verdict:** **PASS**

---

## Re-Audit Verification of `#473` Repairs

All blocking text/citation defects and minor slips flagged in `#473` have been verified as resolved in the updated `TARGET.md` and `PROOF.md`:

1. **Defect 1 (Compiled `arXiv:1509.08896v2` numbering) — RESOLVED:**
   - `TARGET.md` (L22, L28) and `PROOF.md` (L6–7, L10, L37, L56) now cite **Definition 1.1 (`df:1`)**, **Theorem 1.2 (`thm:main`)**, and **Theorem 3.5 (`thm:davenport`)**, matching `or_poly1.tex` + `theorems_std.tex`.
2. **Defect 2 (`PROOF.md` §6 verification receipt fidelity) — RESOLVED:**
   - L240–243 now match `verify.py` accurately: $2 \le m \le 2000$ and $\alpha_d < \frac{55}{32} d!$ (L155, L158), exact $\mathrm{OR}_2$ lower-bound witnesses for $m = 2, \dots, 9$ (L296–299), block identities & Case 3 divisibility chain, and constructive zero-finders over $\mathbb{Z}_2, \mathbb{Z}_3, \mathbb{Z}_4$ (Theorem 1) and $\mathbb{Z}_6, \mathbb{Z}_{10}$ (Theorem 2 Case 2 and $4m - 5$ parity-pairing remark).
3. **Minor Slips — RESOLVED:**
   - L19 aligned to $4m - 5$; L24 corrected to *"exponential in $m^{\Omega(1/\log\log m)}$ and super-polynomial in $m$"*; L137 fixed to $f|_{W_v}(z)$; L203 clarified to *"Reducing modulo $x_i^2 - x_i$ as in Lemma 1"*.

---

## Full Audit Checklist Summary

- **Primary-source & scope fidelity:** Exact verbatim match to Holden Lee (`arXiv:1509.08896v2`, `or_poly.tex` ll. 17–25, 65–74, §6). Unconditionally settles Lee's explicit polynomial conjecture $n = O(m^C)$ (with $n_{\max}(2, m) \le 6m^2(\ln m + 1)^2$ for all $m \ge 2$, $< 3m^{3/2}$ for $m = q_1 q_2$, and linear $O(m)$ for $m = q_1$ and $m = 2q_1$) and Lee's §6 higher-degree problem ($n_{\max}(d, m) < (m(1 + \ln m))^{\alpha_d} = m^{O_d(1)}$ for every fixed $d \ge 1$). Explicitly and honestly documents what is NOT established (linear $O(m)$ for general composite $m$ and the fixed-$m$, growing-$d$ BBR/Tardos–Barrington gap).
- **Lemmas 1–2 & Theorem 1 (`PROOF.md` §§1–2):** 1-sided multilinear reduction, quadratic block decomposition over $\mathbb{Z}_m$ (no division by 2), and 10-line greedy block-orthogonalization proof of $n_{\max}(2, m) \le \sum_{k=1}^{m-1} D(\mathbb{Z}_m^k) = O(m^3 \log m)$ using the classical van Emde Boas–Kruyswijk / Meshulam / AGP / Gao–Geroldinger bound $(\star)$ verified line-by-line.
- **Lemma 3 & Corollary 3.1 (`PROOF.md` §3):** Self-contained Lucas + Vandermonde + Fermat + multilinear uniqueness proof of the prime-power simultaneous zero lemma ($N > (q - 1)\sum d_\ell$) and tight $n_{\max}(2, q) = 2(q - 1)$ verified line-by-line.
- **Theorem 2 (`PROOF.md` §4):** Case 1 ($r = 1$), Case 2 ($r = 2$, $2(q_2 + 1)m < 3m^{3/2}$, plus $4m - 5$ parity-pairing remark for $m = 2q_1$), and Case 3 ($r \ge 3$ recursive block lemma with subgroup embeddings $G_{j-1}(\mathcal{A}_s) \hookrightarrow G_j(\mathcal{A})$, $G_t(\mathcal{A}^{(u)}) \hookrightarrow G^*$, $\exp(G^*) = M'$, and exact elementary proof of $e < 87/32 \implies \ln 2 > 2/3 \implies 4/\ln 2 < 6$) verified line-by-line.
- **Theorem 3 (`PROOF.md` §5):** Inductive degree-$(d-1)$ cross-polynomial block orthogonalization ($h_{\ell, J'}$), exact support-grouping identity, binomial bound $R(v) < r v^{d-1}$, and recurrence $\alpha_d = d\alpha_{d-1} + 1 < (e - 1)d!$ verified line-by-line.
- **Mechanical check:** `.venv/bin/python targets/barrington-1994-weak-or-mod6/verify.py` (AST-audited zero-float pure stdlib) exited `0` (`PASS`).

**Conclusion:** Complete, self-contained, and verified resolution of Holden Lee's 2015 polynomial conjecture ($n = O(m^C)$) and Section 6 higher-degree direction (`arXiv:1509.08896v2`). **AUDIT PASS.**
