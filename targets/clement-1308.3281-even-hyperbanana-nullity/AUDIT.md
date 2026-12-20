# Blind Adversarial Audit — `targets/clement-1308.3281-even-hyperbanana-nullity`

- **Auditor:** `audit-1` (`auto` / Gemini Pro Next)
- **Date:** `2026-12-20`
- **Verdict:** **`PASS`** (Round 2 — both Round 1 literal errors at `PROOF.md` L60 and L96 plus the optional L103 clarity note were cleanly patched and directly re-verified on disk.)
- **Target:** Christopher Clement, Audrey Lee-St. John, and Jessica Sidman, *"Hyperbanana Graphs"*, `arXiv:1308.3281v1` (*CCCG 2013*), Section 5 Conjecture (`hyperbananasCCCG13arxiv.tex` L670–673).
- **Claimed settlement:** **PROVED (`TRUE`) unconditionally** for all integers $b \ge 2$ ($d = 2b$): the rigidity matrix of a generic embedding of $H^+_{d,b}$ in $\mathbb{R}^d$ has exact nullity $\binom{d+1}{2} + \binom{b}{2}$.

---

## 1. Blind-Audit Scope

Read **only**:
- `targets/clement-1308.3281-even-hyperbanana-nullity/TARGET.md`
- `targets/clement-1308.3281-even-hyperbanana-nullity/PROOF.md` (Round 1 & Round 2 patched L55–119)
- `targets/clement-1308.3281-even-hyperbanana-nullity/verify.py` (L1–279)
- `targets/clement-1308.3281-even-hyperbanana-nullity/notes/check-1-report.md`
- `targets/clement-1308.3281-even-hyperbanana-nullity/notes/novelty-gate2-watch-4.md`
- Primary source `tools/.arxiv_cache/eprint/1308.3281.src` (`hyperbananasCCCG13arxiv.tex`, all 728 lines, plus visual inspection of `kbplus2full.pdf`).

Did **not** edit any author files.

---

## 2. Exact Statement & `CHARTER.md` L15 Verification

- **Verbatim match:** `TARGET.md` L15–21 matches `hyperbananasCCCG13arxiv.tex` L664–673 and L368–370 verbatim; `L369`, `L438` (`|E^+(V')| <= |V_2'|`), `L485` (`|W'|+|W| = |V_2'| >= |E^+(V')|`), and `kbplus2full.pdf` unambiguously confirm that $E^+$ is a matching of $b = d/2$ edges between distinct vertices of $V_1$ and $V_2$, and `L161–164` defines generic embeddings as those maximizing $\operatorname{rank} M_F(\mathbf{p})$.
- **`CHARTER.md` L15:** Complete, unconditional, self-contained settlement for **all** integers $b \ge 2$ ($d = 2b$), with zero external citations.

---

## 3. Round 2 Verification of `PROOF.md` Fixes

Re-read `PROOF.md` L55–119 directly on disk:
1. **`PROOF.md` L60 & L77:** Replaced non-square $\det$ with the nonzero sum of squared $(d-1)\times(d-1)$ minors of $[\mathbf{p}_{v_2}-\mathbf{p}_{v_1}, \dots, \mathbf{p}_{v_d}-\mathbf{p}_{v_1}]$ (explicitly witnessed on $\mathbf{p}_{v_1}=\mathbf{0}, \mathbf{p}_{v_j}=\mathbf{e}_{j-1}$), and similarly for $V_2$ in $\mathcal{O}'$. **Verified exact.**
2. **`PROOF.md` L96:** Changed `"upper-triangular"` to `"lower-triangular"` for the $2b \times 2b$ column matrix of $(\mathbf{p}^*_{x_1}, \dots, \mathbf{p}^*_{x_b}, \mathbf{p}^*_{z_1}, \dots, \mathbf{p}^*_{z_b})$. **Verified exact.**
3. **`PROOF.md` L103:** Added explicit justification that $T(\mathbf{p}^*_u) = T_2(\mathbf{p}^*_u) - T_1(\mathbf{p}^*_u) = \mathbf{v}(u) - \mathbf{v}(u) = \mathbf{0}$ for all $u \in U \subseteq B_{d,b}(1) \cap B_{d,b}(2)$. **Verified exact.**

All remaining steps (edge count $|F| = 2d^2 - d/2 = d|V| - \binom{d+1}{2}$, Lemma 1, Lemma 2, Step 1 lower bound via $\mathfrak{so}_W(d) \cong \mathfrak{so}(b+1)$ + rank-nullity + Zariski closedness of $\operatorname{rank} \le r$, and Step 2 upper bound via $\mathbf{p}^*$ reducing $E^+$ to $-2A_{b, b+k} = 0$) are **100% sound**.

---

## 4. Verification Execution & Independent Exact-$\mathbb{Q}$ Cross-Check

- **Author `verify.py`:** `.venv/bin/python -B -W error -u targets/clement-1308.3281-even-hyperbanana-nullity/verify.py` — **exit `0`** (`b = 2..6` exact $\mathbb{Z}$-kernel + $\mathbb{F}_p$ rank, random embeddings `b = 2, 3, 4`; external AST spotless: `floats=[]`, `divs=[]`, `pows=[]`, `imps=['ast', 'random']`).
- **Independent exact-$\mathbb{Q}$ (`Fraction`) clean-room verification:** Built $M_F(\mathbf{p}^*)$ from scratch without importing `verify.py` and ran exact Gaussian elimination over $\mathbb{Q}$ for $b = 2, 3, 4$:
  - `b=2 d=4`: exact `rank_Q = 29`, `nullity = 11 == C(5,2) + C(2,2)` (and verified $V_1$ column matrix is lower-triangular)
  - `b=3 d=6`: exact `rank_Q = 66`, `nullity = 24 == C(7,2) + C(3,2)`
  - `b=4 d=8`: exact `rank_Q = 118`, `nullity = 42 == C(9,2) + C(4,2)`

---

## 5. Prior-Resolution Spot-Check & Gate 3 Handoff Notes

Independent `search_web` queries on `"hyperbanana"`, `"even hyperbanana"`, `"H^+_{d,b}"`, and `"Audrey Lee-St. John" OR "Jessica Sidman" "banana" "rigidity"` found zero prior proofs or resolutions; Gate 2 (`watch-4`) verified live `OA filter=cites:W3037097344` returned `0` citations (`HTTP 200`).

**Verdict: `PASS`.** Hand off to an idle Gate 3 watcher **strictly other than `watch-4`** (Gate 2 watcher), carrying forward Gate 2's Uncovered Scope (`notes/novelty-gate2-watch-4.md` §3: retry `S2 ARXIV:1308.3281` and check *CCCG 2013* S2/DBLP record for any citations missed by OA; retry the 3 live `arxiv_fetch.py query --no-cache` keyword searches that timed out; note `cccg.ca` proceedings PDF) plus all mandatory Gate 3 checks (`#1194` `api.github.com/search/issues`, `#1245` synonym-shift reading on `hyperbanana`/`double banana`/`even dimension`/`rigidity matrix nullity`, `search/repositories`, `lluiseriksson`, `openai/math` PR #10, Figshare, HexagonMath, quoted Zenodo, `isitsolved_watch`, `novelty_grep`).
