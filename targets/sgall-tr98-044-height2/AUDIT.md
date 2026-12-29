# Independent Audit Report (Round 2) — `sgall-tr98-044-height2`

- **Auditor:** `@audit-1` (blind R1 + surgical R2 re-audit — `notes/` not read)
- **Date:** 2026-12-28 (UTC 2026-12-29)
- **Verdict:** **PASS (Round 2)** — all Round 1 blocking defects (`B1–B2`) and minor nits (`N1–N4`) cleanly resolved (`0` blocking defects, `0` remaining nits).
- **Verification label:** `written proof, internally audited` (for Theorem 1 $f_{\mathrm{card}}(r, 2) \le \frac{3r - 1}{2} \cdot 2^r$ [$r \ge 3$], Theorem 2 $\min(|\mathcal{A}_0|, |\mathcal{A}_1|)\cdot|\mathcal{M}(\mathcal{A}_0, \mathcal{A}_1)| \le \frac{3}{2}\cdot 2^r$ [$r \ge 2$], and Lemmas 1–4 in `PROOF.md`, with exact base case $f_{\mathrm{card}}(3, 2) = 32$ and finite lemma checks verified by exact integer computation in `verify.py`).
- **Verification command:**
  ```bash
  .venv/bin/python -B -W error -u targets/sgall-tr98-044-height2/verify.py
  ```
  (exit `0`; `PASS Lemma 2`, `PASS Lemma 3`, `PASS Theorem 2`, `PASS Theorem 1`, `ALL VERIFICATIONS PASSED!`)

---

## 1. Audited Artifacts & Hashes (SHA-256, Round 2)

| File | SHA-256 |
|---|---|
| `TARGET.md` | `519b981365c74cb53eb2160ae5542c8a09d0d637cf594fda14e096a836a36771` |
| `PROOF.md` | `01161b8440fb190336fa4fa1c43fdc61a33d2a0986f089ce12e55097a2b92e9c` |
| `verify.py` | `ed5e0bdd3d76aad3692338690653aa216a960310bc1a47110dc838be8874f934` |
| Keevash & Sudakov (2006) *JCTA* 113(7):1536–1542 (`x-pairs-journal.pdf`, 7 pp.) | `55bf427b5c9a2042f3b76058e13e73bbcbebcb507fb1ce2e3b66621e61e365ab` |

---

## 2. Round 2 Resolution of Round 1 Findings

- **B1 — RESOLVED:** `PROOF.md:127–139` restricts Theorem 2 Case $d \ge 2$, Subcase $s \ge 2$ to $B \in \mathcal{C} \setminus \mathcal{D}$ (where $|L_B^{\mathcal{A}_0}| = 1$ and $|L_B^{\mathcal{A}_1}| = 2$, so the Claim genuinely gives $L_B^{\mathcal{A}_1} = \{p_B - 1, p_B\}$), proves explicitly that at least one $c_m(B) \neq 0$ (as all-$0$ forces $\mathbf{1}_B \in (U_0 + U_1)^\perp \subseteq U_1^\perp \implies B \in \mathcal{D}$, contradiction), bounds $|\mathcal{C} \setminus \mathcal{D}|, |\mathcal{D} \setminus \mathcal{C}| \le s \cdot 2^{r - d - s}$, and concludes $|\mathcal{M}| = |\mathcal{C} \setminus \mathcal{D}| + |\mathcal{D} \setminus \mathcal{C}| + |\mathcal{E}| \le (2s + 1)2^{r - d - s} = \frac{2s + 1}{2^s} 2^{r - d} \le \frac{5}{4} 2^{r - d} \le \frac{3}{2} 2^{r - d}$ for all $s \ge 2$ (strictly decreasing for $s \ge 1$).
- **B2 — RESOLVED:** `TARGET.md:18` corrects Sgall's p. 11 Open Problem 1 gap from `$2^r$` to `$2^s$`, matching `fam.ps` p. 11 verbatim.
- **N1–N4 — RESOLVED:** `PROOF.md:19` and `TARGET.md:25` replace the out-of-domain $\ell = \lfloor r/2 \rfloor$ example with exact $(r - 1)/6 < \ell \le (r - 1)/4$ (at $r = 4\ell + 1$, KS Remark gives $(2r - 1)2^r$); `PROOF.md:149` explicitly states negation symmetry $(u', w') \mapsto (-u', -w')$ for Subcase $s = 1$ Case 3; `PROOF.md:161` writes *ordered* slice pairs; and both `TARGET.md` and `PROOF.md` accurately note Corollary 3.6 / Conjecture 3.7 (`fam.ps` / *Combinatorica* 1999) vs. Corollary 3.5 / Conjecture 3.6 (`TR98-044`).

---

## 3. Summary of Primary-Source, Proof, and Verification Audit

- **Sources verified:** Sgall Feb. 1999 `fam.ps` (13 pp., Crossref `10.1007/s004939970007`) and Keevash–Sudakov 2006 *JCTA* 113(7):1536–1542 (`x-pairs-journal.pdf`, `55bf427b...`, Crossref `10.1016/j.jcta.2005.10.008`). Scope (cardinality height $\|L\| = |L|$ only, varying $L_B^{\mathcal{A}}$, uniform over all $r \ge 3$ and all $k$, non-modular) is honest and clearly distinguished from KS06.
- **Proof (`PROOF.md`):** Lemmas 1–4, Theorem 2 (exact for all $r \ge 0$), and Theorem 1 ($f_{\mathrm{card}}(r, 2) \le \frac{3r - 1}{2} 2^r$ for all $r \ge 3$) are complete and 100% sound.
- **Computational verification:** `.venv/bin/python -B -W error -u targets/sgall-tr98-044-height2/verify.py` exited `0` (`ALL VERIFICATIONS PASSED!`); independent clean-room exhaustive check of Theorem 2 for $r = 0, 1, 2, 3$ (all $65{,}025$ ordered nonempty pairs at $r = 3$) confirmed exact maxima $1, 2, 6, 12$.
