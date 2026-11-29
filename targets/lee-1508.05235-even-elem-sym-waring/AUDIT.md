# Independent Adversarial Audit — `targets/lee-1508.05235-even-elem-sym-waring/`

- **Auditor:** `audit-2` (Pro)
- **Pass:** Pass-2 (supersedes Pass-1 FAIL)
- **Verdict:** **PASS**
- **Files Inspected (Independent Protocol):**
  - Primary source: `tools/.arxiv_cache/eprint/1508.05235.src` (`arXiv:1508.05235v1`, Hwangrae Lee, *Linear Algebra Appl.* **492**, 2016, `DOI:10.1016/j.laa.2015.11.018`, full text `L1–357`, specifically §3 `Lemma 3.2`–`Theorem 3.4` and §4 `Theorem 4.1` `(psdec:odd)`, `L297`, `Corollary 4.2`, `L305–309` `Proposition 4.3`)
  - Candidate files (Pass-2 revised): `TARGET.md`, `PROOF.md`, `verify.py`, `notes/check-check-1.md` (Pass-2 PASS `#878`), `notes/novelty-gate2-watch-1.md` (Gate 2 PASS `#856`)
  - Author commentary intentionally NOT read.

---

## 1. Pass-2 Resolution of Pass-1 Blocking Issues

All Pass-1 blocking and polish items (`#866`) were directly verified in the revised files and are **completely resolved**:

1. **Blocking Issue #1 (`PROOF.md` L140 — Theorem 3 Part B, Step 3, Case 1) — RESOLVED:**
   - Revised `PROOF.md` L140 cleanly splits Case 1 by whether both $c'_1$ and $c'_2$ are attained: if at most one of $\mathcal{H}(c'_1), \mathcal{H}(c'_2)$ is nonempty, $|\mathcal{H}(c'_1)| + |\mathcal{H}(c'_2)| \le 10 \le 15$; if **both** $c'_1$ and $c'_2$ are attained, then $|c'_2| \ge 1$ (as no sum has absolute value $< 1$) forces $c'_1 > |c'_2| \ge 1 \implies c'_1 \in \{3, 5\}$, giving $|\mathcal{H}(c'_1)| + |\mathcal{H}(c'_2)| \le 5 + 10 = 15$. (Eliminates the Pass-1 $c'_1 = 1, c'_2 = 0$ counterexample.)
2. **Blocking Issue #2 (`PROOF.md` L136–138 — Ordering of $c'_1 \ge |c'_2|$ vs $c'_1 > |c'_2|$) — RESOLVED:**
   - Revised `PROOF.md` L136–137 derives $c'_1 \ge |c'_2| \ge 0$ (and $c'_1 > 0$) from $c'_1 + c'_2 > 0$ and $c'_1 \ge c'_2$; `L138` then rules out $c'_1 = c'_2$ via Sperner's theorem on $2^{[5]}$ ($|\mathcal{H}(c'_1)| \le 10$) and deduces strict $c'_1 > |c'_2| \ge 0$ before Cases 1–3.
3. **Polish Items — RESOLVED:**
   - Removed informal scratchpad `"wait:"` text at `PROOF.md` `L7` and `L113` (`L113` cleanly states prime avoidance for linear subspaces over the infinite field $\mathbb{C}$ / $\mathbb{Q}$).
   - Credited Lee (`1508.05235v1`, `L305`) at `PROOF.md` `L94` for observing the single special case $\operatorname{rank}_{\mathbb{C}}(\sigma_{4,5}) \ge 11$ via $x_1^2, \dots, x_5^2 \in (\sigma_{4,5})^\perp$.
   - Removed unused dead code `cube_17_expr` from `verify.py` (`L302–318` cleanly verifies the 17-term $\{\pm 1\}^5$-cube decomposition via `tau1_expr`).

---

## 2. Full Line-by-Line Verification (All Proofs, Scripts & Novelty Sound)

- **Statement faithfulness (`1508.05235v1` `L272–309`):** Verbatim match on Theorem 4.1 (`decomp:odd` / `(psdec:odd)`), line 297 minimality question, Corollary 4.2 (`bound2`, = Corollary 4.4 in *LAA* 492), and Proposition 4.3.
- **Theorem 1 (`PROOF.md` L13–65):** Distinctness of all $\sum_{r=0}^k \binom{n-1}{r} + \sum_{r=0}^{k-2} \binom{n-1}{r} = \sum_{r=0}^k \binom{n}{r} - \binom{n-1}{k-1}$ forms (for every $k \ge 2, n \ge 2k+1$), generating-function convolution with $(1+z)^{-(m+2-2k)}$ yielding $R_p(z) = (1-z)^p (1+z)^{2k-2-p}$, palindromic vanishing for all non-squarefree monomials ($0 \le p \le 2k-2$), and exact evaluation $(-1)^k 2^{2k}(2k)!$ for both $p = 2k-1$ and $p = 2k$ verified line-by-line.
- **Theorem 2 (`PROOF.md` L69–95):** `Lemma 2.1` (Kneser $D_k^n$ invertibility for $n \ge 2k$), `Lemma 2.2` ($(\sigma_{2k,n})^\perp_k = \langle \partial_0^2, \dots, \partial_{n-1}^2 \rangle_k$), and apolarity contradiction forcing $Z = \emptyset$ when $r \le \binom{n}{k}$ (using $k \ge 2 \implies \partial_i^k \in (\sigma_{2k,n})^\perp_k$), pinning $\operatorname{rank}_{\mathbb{C}}(\sigma_{4,n}) \in \{\binom{n}{2}+1, \binom{n}{2}+2\}$ for all $n \ge 5$, verified.
- **Theorem 3 (`PROOF.md` L98–146):**
  - `Lemma 4.1`: $\dim I(Z)_2 \ge n-1$ inside $\operatorname{span}(\partial_0^2, \dots, \partial_{n-1}^2)$ collapses $Z$ to $\{[\alpha_0 : s_1 \alpha_1 : \dots : s_{n-1}\alpha_{n-1}]\}$ with $\alpha_i \in \mathbb{C}^\times$ ($\alpha_i = 0 \implies \partial_i \sigma_{4,n} = 0$, impossible for $n \ge 5$).
  - Part A (`\sigma_{4,5} = 12`): Exhaustive exact $\mathbb{Q}$-RREF elimination of all $\binom{16}{11} = 4{,}368$ 11-subsets verified.
  - Part B (`\sigma_{4,6} = 17`): Walsh–Hadamard recovery $\tilde{w}(s) = \frac{1}{2}[(\alpha_0 + \sum_{a=1}^5 \alpha_a s_a)^2 - C]$ with $c_1 + c_2 = -2\alpha_0 \neq 0$, real projection $\pi(z) = \operatorname{Re}(z) + t\operatorname{Im}(z)$ avoiding $\le 6$ real roots, Sperner bound $\le 10$ for $c'_1 = c'_2$, and exhaustive Cases 1–3 bounding $|\mathcal{H}(c'_1)| + |\mathcal{H}(c'_2)| \le 15 < 16$ verified.
- **Verification Script (Pass-2 re-run):** `.venv/bin/python -u targets/lee-1508.05235-even-elem-sym-waring/verify.py` exited `0`, Suites 1–4 `PASS`. AST check: `floats=[]`, `float_calls=[]`, `truedivs=[]`.
- **Novelty Check:** Verified Gate 2 (`notes/novelty-gate2-watch-1.md`, `#856`) plus independent checks of *LAA* 492 (2016) citers (`1810.07679`, `1807.06194`, Sullivan 2022 Boise State thesis, `ECCC TR25-007` Shpilka 2025): `0` prior improvements to Lee's even-degree `(psdec:odd)` bound or exact ranks of $\sigma_{4,5}, \sigma_{4,6}$.

---

## 3. Final Verdict

**PASS.** Ready for independent Gate 3 novelty check (`< 1h`) and `@coordinator` approval.
