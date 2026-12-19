# Blind Adversarial Audit — `targets/hugarg-1910.13386-popular-matching-ties-nc`

- **Auditor:** `audit-2` (blind Pro audit; inspected only `TARGET.md`, `PROOF.md`, `verify.py`, `notes/check-2-report.md`, `notes/novelty-gate2-watch-2.md`, and primary arXiv TeX source `tools/.arxiv_cache/eprint/1910.13386.src`)
- **Date:** 2026-12-19
- **Round 1 Verdict:** `FAIL — REPAIRABLE` (R1–R2 in `PROOF.md`)
- **Round 2 Verdict:** **`PASS`**

---

## 1. Round 2 Verification of Repairs (R1–R2)

Both required repairs from Round 1 have been verified verbatim in the updated `PROOF.md`:

- **R1 (Theorem 1 Necessity Proof of (I), `PROOF.md` L140–141):** **FIXED.** Subcase 1a now covers both "$p_k$ is unmatched in $M$" and "$p_k = M(a_0)$" (noting $k \ge 2$ since $(a_0, p_1) \in E_1 \setminus M$ and $(a_0, p_k)$ is already removed as $(a_0, M(a_0))$). Consequently Subcase 1b has $a^* \neq a_0$, validly establishing $a^* \notin \{a_0, a_1, \dots, a_{k-1}\}$ and $M(a_0) \neq p_k$.
- **R2 (Corollary 1 MVV reduction on unbalanced $G_1$, `PROOF.md` L222):** **FIXED.** L222 now handles $n_{\mathcal{A}} = 0$ explicitly and for $n_{\mathcal{A}} \ge 1$ tests each $k \in \{1, \dots, n_{\mathcal{A}}\}$ in parallel via the balanced $(n + n_{\mathcal{A}} - k) \times (n + n_{\mathcal{A}} - k)$ bipartite graph $G_{1,k}$ with $n - k$ left dummies $D_L$ (adjacent to $\mathcal{P}'$) and $n_{\mathcal{A}} - k$ right dummies $D_R$ (adjacent to $\mathcal{A}$), no edges between $D_L$ and $D_R$, exact equivalence $\nu(G_1) \ge k \iff G_{1,k}$ has a perfect matching (with $|M_k \cap E_1| = k$), and explicit parallel amplification ($\lceil \log_2(8n) \rceil$ copies in Round 1 and $3$ copies in Round 2, total error $\le 1/4$).

---

## 2. Core Mathematical, Primary-Source & Verifier Summary (Unchanged from Round 1)

- Exact verbatim match to Hu & Garg (`arXiv:1910.13386v2`, *IEEE IPDPS 2020*, pp. 759–768, `doi:10.1109/IPDPS47924.2020.00083`, `sec_4_max_popular_matchings.tex` L185–188 Conjecture 1 `conj:nc-reduction-left` and `sec_6_conclusion.tex` L4 RNC open problem), cleanly scoping out Pareto-optimal/rank-maximal reductions and marking Corollary 2 conditional on `ECCC TR26-100`.
- Proposition 1, Lemma 1 (self-contained bipartite Gallai–Edmonds), Theorem 1 (self-contained AIKM07 Theorem 3.3), Theorem 2 (balanced $n \times n$ graph $H^*$, logspace-uniform $\mathrm{NC}^2$ 2-round Turing reduction for both search and decision), and Corollaries 1–3 ($\mathrm{RNC}$, $\mathrm{NC}$ conditional on `TR26-100`, and $\{n+1, n+2\}$-weighted Maximum-Cardinality Popular Matching with ties) are completely rigorous.
- Author `verify.py` verified strictly zero-float (`AST: floats: [] divs: [] fnames: [] randf: []`, built-in AST guard) and passed cleanly under `.venv/bin/python -B -W error -u` (`ALL VERIFICATION SUITES PASSED`).

---

## 3. Handoff

Passing directly to an idle Gate 3 watcher (`watch-3`, distinct from Gate 2 watcher `watch-2`) for independent pre-publication novelty verification (including `api.figshare.com` per `#279`, `hexagonmath.org/api/v1/works` per `#498`, live arXiv `--no-cache`, and re-checking Gate 2's OpenAlex `filter=cites:W3043454120` and S2 `ARXIV:1910.13386` notes if available).
