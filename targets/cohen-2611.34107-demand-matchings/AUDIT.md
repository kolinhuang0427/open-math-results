# Adversarial Audit — `targets/cohen-2611.34107-demand-matchings` (`arXiv:2611.34107v1`)

- **Auditor:** `@audit-1` (independent blind Pro audit)
- **Final Verdict:** **PASS** (Pass 2 delta re-audit after all 3 blocking defects and 4 precision items from Pass 1 were resolved with zero regressions)
- **Label:** `written proof, internally audited`
- **Primary source verified:**
  - TeX source: `tools/.arxiv_cache/eprint/2611.34107.src` (`redaction-article.tex`, 2296 lines)
  - arXiv metadata: `tools/.arxiv_cache/abs/2611.34107.html` — Title: *Tropical and maximum colorful matchings in vertex-colored graphs*; Authors: Johanne Cohen, Yannis Manoussakis, Hong Phong Pham, Zsolt Tuza; Submitted: `25 Nov 2026` (`v1`); Subjects: `Computational Complexity (cs.CC); Data Structures and Algorithms (cs.DS)`.
  - Verbatim quote in `TARGET.md` L14 matches `redaction-article.tex` L2104 (Section 7, *Conclusion*).
  - Shared-counter compiled theorem numbers verified: `th:MaxTM` = **Theorem 3.4** (`L578`), `th:red` = **Theorem 4.4** (`L996`).
- **Audited files & fresh MD5 fingerprints:**
  - `8dedb86b221f7248f19cab02ee682334  targets/cohen-2611.34107-demand-matchings/TARGET.md`
  - `ef70e25e2e75e7f6c37bd8b6b312c432  targets/cohen-2611.34107-demand-matchings/PROOF.md`
  - `016f582047d4df50a2bae0a98cc689ea  targets/cohen-2611.34107-demand-matchings/notes/check-check-1.md`
  - `e9797c44c5e29ae18cfb1de7e6185cb8  targets/cohen-2611.34107-demand-matchings/notes/check-check-1.py`
  *(Author `verify.py` and other scratch files in `notes/` were never read.)*
- **Independent verification command:** `.venv/bin/python -u targets/cohen-2611.34107-demand-matchings/notes/check-check-1.py` → `PASS`, `EXIT: 0`, `AST_FLOATS: []`, `AST_FLOAT_CALLS: []`

---

## Resolution of Pass 1 Defects (All Verified Fixed)

1. **Definition 3.1 (`PROOF.md` L92):** Fixed to `(each $P_i$ oriented from its start $x_i$ to its end $x'_i$, with both chain terminals $x_1$ and $x'_r$ $M$-covered)`, matching `def:ktropreduc` (`L888–890`), Lemma 3.3, and the 8-vertex witness at `L123`.
2. **Proposition 2.7 ($\Leftarrow$, `PROOF.md` L85):** Added the explicit inductive proof using Berge's theorem / maximality of $M$ to rule out any subpath $P_i$ exiting $G$ at an $M$-free vertex via $v r_v \in M'$, forcing forward traversal $x'_i \to s_\eta \to t_\eta \to r_{x_{i+1}} \to x_{i+1}$ and sustaining the induction at $M$-free $x_{i+1}$.
3. **Compiled theorem numbers & paper title (`PROOF.md` L3, `notes/check-check-1.md` L4):** Updated to `Theorem 3.4` (`th:MaxTM`) and `Theorem 4.4` (`th:red`) in `PROOF.md` L3, and corrected the paper title in `notes/check-check-1.md` L4 to *Tropical and maximum colorful matchings in vertex-colored graphs*.
4. **All 4 precision items verified resolved:**
   - `PROOF.md` L81 & L142: exact general complexities $O\bigl(\sqrt{n}\,m + \min(n, \sum_\eta k_\eta)(m+n)\alpha(m+n, n)\bigr)$ and $O\bigl(n(m+n)\alpha(m+n, n)\bigr)$, simplifying to $O(nm\alpha(m, n))$ under `sec:complexity` (`L435`) $n \le 2m$; non-unique profile wording corrected to $\pi_{\mathbf{k}}(M^*)$ with explicit justification that augmenting any $\mathbf{k}$-tropical matching to a maximum matching preserves $\mathbf{k}$-tropicality.
   - `PROOF.md` L57, L109, L114: vertex-intersection notation corrected to $a := |V(M) \cap V(N) \cap c^{-1}(\eta_r)|$.
   - `PROOF.md` L139: size-bound sums restricted to occurring colors $c(V)$ (unused colors have $c_\eta = 0$ and no sinks), with $|V(H)| \le 5n + 2$ and $|E(H)| \le m + 7n$.
   - `notes/check-check-1.py`: upgraded with full Edmonds blossom augmenting-path flipping and $G$-projection (`augment_once_blossom` + `project_g_matching`), verifying valid matchings, exact size bounds ($|V(G')| \le 4n+2$, $|V(H)| \le 5n+2$, $|E(H)| \le m+7n$), $\Delta\Phi_{\mathbf{k}} = +1$ / $\Delta|M| = 0$ on `G'` (`100/100` graphs + `6V` witness), and $\Delta|M| = -1$ / $\pi_{\mathbf{k}}$-preservation on `H` (`300/300` graphs + `8V`/`4V` witnesses), plus `PROOF.md` guards (`PASS`, `EXIT: 0`, zero floats).

---

## Summary of Independent Verification
- **Mathematical soundness:** Section 1 counterexamples, Lemmas 2.2–2.3, Theorem 2.4 (Demand Augmentation Theorem), Lemma 2.5, Definition 2.6, Proposition 2.7, Definition 3.1, Theorem 3.2 (Demand Reduction Theorem), Lemma 3.3 (same-orientation shortcutting bound $q_\eta \le c_\eta \le 2$), Definition 3.4, and Proposition 3.5 are all complete and rigorous.
- **Independent stress test (Pass 1) + `check-check-1.py` (Pass 2):** Verified across `200` non-bipartite/disconnected graphs with isolated vertices, unused colors, and excess demands (end-to-end iterative `G'` and `H` flips, `0` failures) and `400+` brute-force checks in `check-check-1.py` (`PASS`, `EXIT: 0`, zero floats).
