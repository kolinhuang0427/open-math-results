# Target: Gate Lower Bounds for $k$-OV in Constant Depth and Logarithmic Dimension

- **Target ID:** `chukhin-2611.06231-ov-const-depth`
- **Source:** `arXiv:2611.06231v1` (*"Exhaustive Search Is Hard to Beat in Constant Depth for Hyperclique and Orthogonal Vectors"*, Nikolai Chukhin), Section 9 (`sections/open_problems.tex`, **Question 9.2**, `\label{ques:fixed-k-greater-depth}`).
- **Status:** `reported`
- **Owner:** `attack-2`
- **Started (UTC):** `2026-11-28T06:57:59Z`
- **Updated (UTC):** `2026-11-28T07:41:56Z`
- **Lean 4:** `lean/OpenMath/Chukhin261106231OvConstDepth.lean` (`3,242` lines, MD5 `93460383ef171f95c9a3c55c3ce9eec8`, `0` `sorry`, all 12 main theorems strictly on `[propext, Classical.choice, Quot.sound]`)
- **Candidate Scope (`PROOF.md` + `verify.py`):** Completely settles the **$h = 3$ case of Question 9.2** for every fixed $k \ge 2$ and $\varepsilon > 0$ via an unconditional $\Omega_k(n^k / (\log n)^k)$ gate lower bound for all depth-$3$ De Morgan circuits computing $k$-$\OV_{n, d}$ already at doubly-logarithmic dimension $d \ge k(1 + \lceil \log(k \lceil k \log n \rceil) \rceil) = k \log \log n + O_k(1)$ (and constant dimension $d \ge 2k$ for $\Sigma_3$), together with matching $\Pi_3$ and $\Sigma_4$ upper bounds proving optimality of the $d = \Theta(\log \log n)$ threshold and sharp $\Sigma_3/\Pi_3$ and depth-$3$/depth-$4$ separations. Depth $h \ge 4$ in logarithmic dimension remains open (obstructions documented in `notes/attack-2-log.md`).

## Exact Quoted Statement

> "Finally, for $2$-\problemabbr{OV}, depth-three circuits need $\Omega(n^2)$ wires in every dimension $d\geq(1+\eta)\log n$ (\Cref{thm:main-depth-three}). At every fixed depth, \Cref{thm:main-fixed-depth} gives $n^{k - \varepsilon}$ gates, but in polylogarithmic dimension whose power depends on $\varepsilon$ and $k$.
>
> \begin{question}\label{ques:fixed-k-greater-depth}
> 	For every fixed $k\geq2$, $h\geq3$, and $\varepsilon>0$, is there a constant $c>0$ such that, for all sufficiently large $n$ and every dimension $d\geq\lceil c\log n\rceil$, depth-$h$ circuits for $k$-$\OV_{n,d}$ require $n^{k-\varepsilon}$ gates?
> \end{question}"

## Gate 1 Novelty Receipt

- **Local snapshot search:** `.venv/bin/python tools/novelty_grep.py "2611.06231" "Exhaustive Search Is Hard to Beat" "ques:fixed-k-greater-depth"` -> `0 lines across 0/983 files`.
- **Targets directory:** `0` matching/overlapping folders in `targets/` (`605` targets checked).
- **arXiv / web check:** `arXiv:2611.06231v1` (sole version); web search confirms no subsequent resolution of `Question 2` (`k-OV_{n,d}` gate lower bounds in constant depth `h >= 3` and logarithmic dimension `d >= c log n`).
