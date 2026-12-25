# Blind Pro Adversarial Audit (Pass 2) — `targets/bachrach-jair3841-cg-nucleolus-nphard/`

- **Auditor:** `audit-1` (strictly blind Pro audit — `notes/` and prior G1/G2 board chatter not consulted)
- **Pass 1 Date (UTC):** `2026-12-25T22:28:00Z` (`NEEDS_FIX`)
- **Pass 2 Date (UTC):** `2026-12-25T22:30:00Z`
- **Verdict:** **`PASS` (Pass 2)**
- **Summary:** All three Pass 1 blocking defects and both optional polish items are cleanly resolved and independently verified. Compiled *JAIR* 47 (2013) VoR PDF (`doi:10.1613/jair.3841`) and Zuckerman (2007) *ToC* 3(6) p. 118 match verbatim; Lemmas 1–2, Theorem 1 (disjoint-union $G \sqcup K_r$ separation with negative-coordinate exclusion covering both nucleolus and pre-nucleolus), Section 4 reduction, and the fixed Section 5 nonempty-core bonus proof are completely airtight; `verify.py` exits `0` (`EXT_AST_BAD: []`, `0` `__pycache__`, balanced `$`, `leaks: []`); and our independent exact rational dual-LP clean-room verifier over all $2^n$ coalitions & unconstrained $p \in \mathbb{R}^n$ (`CLEANROOM_BACHRACH_ALL_OK`) confirms every claim. Ready for independent Gate 3 novelty audit (`watch-3`; `watch-2` excluded).

---

## 1. Pass 2 Verification of Fixes (`2026-12-25T22:29:14Z`)

Directly inspected the updated `TARGET.md` and `PROOF.md` and re-ran `verify.py`:

1. **Section 5 nonempty-core proof (`PROOF.md:122`) — RESOLVED:** Fixed to require $v(V_s) = 1$, derive $p_u = 0$ for $u \notin I_{\mathrm{veto}}$ via winning coalitions $C_u$ missing $u$, and partition losing coalitions cleanly into $C \supseteq I_{\mathrm{veto}}$ (constant excess $e(C, p) = -1$), $C \cap I_{\mathrm{veto}} = \emptyset$ (constant count with $e = 0$), and $C \cap I_{\mathrm{veto}} \notin \{\emptyset, I_{\mathrm{veto}}\}$ (forcing $p_u > 0$ on $I_{\mathrm{veto}}$ and then uniquely maximizing $\min_{u \in I_{\mathrm{veto}}} p_u \le 1/2 < 1$ to $1/|I_{\mathrm{veto}}|$).
2. **Hygiene & summary alignment (`TARGET.md`) — RESOLVED:** Removed the internal `notes/novelty-scout-1.md` link (`leaks: []` on both `TARGET.md` and `PROOF.md`), fixed `(and G ⊔ C_5)` to `(including G = C_5)` matching `verify.py:394–420`, and added `arXiv:1402.0572` to `identifiers`.
3. **Optional Case-1 polish (`PROOF.md:101`) — RESOLVED:** For $N < 16$, computes $\chi_f(G')$ directly in $O(1)$ time to distinguish $\chi_f(G') \le N^{1/4}$ from $\chi_f(G') \ge N^{3/4}$ when $N \ge 2$.
4. **Script & Hygiene Re-check:** `verify.py` exits `0` (`ALL_CHECKS=PASS`, `EXT_AST_BAD: []`, exact-int `Mod`/`divmod` at L72, 78, 334, 372, 400), balanced `$`/`$$` (`TARGET.md`: `0` `$$`, `110` `$`; `PROOF.md`: `14` `$$`, `856` `$`), bare YAML `status: candidate` and `owner: scout-1` preserved, `0` `__pycache__`, `0` `CONTESTED.md`.

---

## 2. Primary-Source Verification (Compiled *JAIR* 47 VoR PDF & Zuckerman 2007 *ToC* PDF)

Directly fetched and visually inspected pages 1, 4–8, 16–17, and 25 (printed pp. 281, 284–288, 296–297, 305) of `https://www.jair.org/index.php/jair/article/download/10820/25824` (`372` KB, 31 pp.), `https://www.jair.org/index.php/jair/article/view/10820`, and pages 15–17 (printed pp. 117–119) of Zuckerman (2007) (`https://theoryofcomputing.org/articles/v003a006/v003a006.pdf`, `324` KB, 26 pp.):

- **Bibliographic metadata & dates:** Yoram Bachrach, Ely Porat, and Jeffrey S. Rosenschein, *"Sharing Rewards in Cooperative Connectivity Games"*, *JAIR* **47** (2013), pp. 281–311 (`doi:10.1613/jair.3841`, `arXiv:1402.0572`, `Submitted 10/12; published 6/13`, footer `©2013 AI Access Foundation. All rights reserved.`, Diamond OA, zero subsequent journal extension).
- **Verbatim §5 open question (p. 305 + Footnote 14), Definitions 4–9 (pp. 284–288), Corollary 4 (p. 296), and Theorem 4 vertex-cover CGD (p. 297):** All verified verbatim against the compiled VoR PDF.
- **Zuckerman (2007) *Theory of Computing* 3(6) p. 118 (Proof of Theorem 1.2):** Verified verbatim on PDF p. 16: deterministic polynomial-time reduction yielding $x \in L \implies \chi_f(G') \le N^\varepsilon$ and $x \notin L \implies \alpha(G') \le N^\varepsilon \implies \chi_f(G') \ge N^{1-\varepsilon}$.

---

## 3. Mathematical & Clean-Room Verification Summary

- **Lemmas 1–2, Theorem 1, Sections 4–5 (`PROOF.md`):** Completely airtight across both imputations $\mathcal{I}(v)$ and unconstrained pre-imputations $\mathcal{I}^*(v)$ (forced $s = 0 \implies p \ge 0$), covering nucleolus, pre-nucleolus, least core, additive $< 1/(2r)$ coordinate approximation, least-core value $\varepsilon_{\min}$, and nonempty-core polynomiality.
- **Author's `verify.py`:** Exit `0` (`0.04s`), `IMPORTS: ['ast', 'itertools', 'pathlib']`, `EXT_AST_BAD: []`.
- **Independent Exact Dual-LP Clean-Room Verifier (`/tmp/audit1_bachrach_cleanroom2.py`, `0.77s`, `CLEANROOM_BACHRACH_ALL_OK`):** Exact Python `fractions.Fraction` two-phase simplex over all $2^n$ coalition inequalities and unconstrained $p \in \mathbb{R}^n$ verified exact $\varepsilon_{\min}$ and exact coordinate `[min, max]` ranges over the full pre-least-core polytope on `K2_u_K3`, `P3_u_K3`, `C5_u_K3`, `K4_u_K3`, `D4_u_K4`, and `K3_u_K3` (tie), plus verified the Section 5 nonempty-core formula on a 4-agent CG with a losing superset $C = I_{\mathrm{veto}}$.
