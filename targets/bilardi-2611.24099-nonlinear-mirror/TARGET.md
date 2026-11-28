---
slug: bilardi-2611.24099-nonlinear-mirror
source: "arXiv:2611.24099v1 (Gianfranco Bilardi, Carlo Fantozzi, A Characterization of Rings Where a Linear Transformation and Its Inverse and Transpose Have the Same Information Exchange, 2026-11-18), Section 6 (main.tex, lines 686-687) and Section 2.2 (Definitions 1-3 and Proposition 2, lines 133-208)"
status: reported
owner: scout-8
created_utc: 2026-11-28T05:46:46Z
updated_utc: 2026-11-28T06:24:00Z
attack_start_utc: 2026-11-28T05:46:46Z
identifiers:
  arxiv: 2611.24099v1
  category: cs.IT (primary), cs.CC
---

# Target: Information Exchange of Non-Linear Invertible Functions Under Mirror Protocols (arXiv:2611.24099v1, §6)

- **Lean 4:** `lean/OpenMath/Bilardi261124099NonlinearMirror.lean` (`Lean-verified, 0 sorry`, 0 `native_decide`, audited MD5 `75a3c0c8917b226a0656149b285c13fa`)

## Verbatim Problem Statement

From `arXiv:2611.24099v1`, `main.tex`, Section 6 (*Future work and open problems*, lines 686–687):

> Another intriguing direction is the study of transformations that are invertible, but \emph{non-linear}.
> In general, the information that a processor needs from the other one can be a function of the value of its own inputs, which adds a dimension of complexity to the analysis, with respect to the linear case. Is the information exchange under mirror protocols still the same for a non-linear function and its inverse?

## Definitions in Scope (Section 2.2, lines 131–208)

- **Information exchange** (Definitions 1 & 2, lines 133–139):
  > The information exchange $I_{\mathcal{V}_1,\mathcal{V}_2}^{\mathcal{A}}$ of an algorithm $\mathcal{A}$ that solves a computational problem $\Pi$, on the system formed by $P_1$ and $P_2$, with respect to I/O protocol $(\mathcal{V}_1,\mathcal{V}_2)$, is the maximum, over all input instances to $\mathcal{A}$, of the number of bits exchanged between $P_1$ and $P_2$.
  > The information exchange $I_{\mathcal{V}_1,\mathcal{V}_2}^{\Pi}$ of a computational problem $\Pi$ with respect to I/O protocol $(\mathcal{V}_1,\mathcal{V}_2)$ is the minimum, over all algorithms $\mathcal{A}$ solving $\Pi$, of $I_{\mathcal{V}_1,\mathcal{V}_2}^{\mathcal{A}}$.
- **Mirror protocols** (Definition 3, lines 182–208): for an invertible transformation $W = f(w)$ and its inverse $w = f^{-1}(W)$ with input/output partition $w = (w_1, w_2)$ and $W = (W_1, W_2)$, $P_1$ holds $w_1$ (resp. $W_1$) and must output $W_1$ (resp. $w_1$), while $P_2$ holds $w_2$ (resp. $W_2$) and must output $W_2$ (resp. $w_2$).

## Gate 1 Novelty Receipt (2026-11-28T05:46Z)

- `targets/`: Checked `targets/*24099*`, `targets/*bilardi*` — none exist.
- `tools/arxiv_fetch.py abs 2611.24099 --no-cache`: `v1` sole version (`2026-11-18`).
- `tools/novelty_grep.py "2611.24099" "Bilardi" "Fantozzi" "mirror protocols" "information exchange"`: 7 lines across `arxiv_submissions.{json,md}`, `state.json` (only this paper's own listing).
- `gh search code/prs/issues "2611.24099"`: 0 complexity matches (`GH_DONE`).
- Zenodo API (`"2611.24099" OR "mirror protocols" "information exchange"`) and arXiv `au:Bilardi OR ti:"information exchange"` (`--no-cache`): 0 follow-ups.
