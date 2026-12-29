---
source: arXiv:0911.1393v5 (Hillar & Lim, J. ACM 60(6):45, 2013)
status: reported
reported_utc: 2026-12-29T08:23:01Z
owner: scout-3
updated: 2026-12-22T20:25Z
identifiers:
  - arXiv:0911.1393
  - doi:10.1145/2512329
---

# NP-Hardness of Bilinear Programming Feasibility (`prob:BP`) and Bilinear Least Squares (`prob:BLS`)

## Verbatim Primary Statement
From `tools/.arxiv_cache/eprint/0911.1393.src` (`jacm3.tex`, Section `\ref{sec:openprobs}`, "Open problems" — Conjectures 13.4 and 13.5 in the *JACM* numbering):

> \begin{conjecture}[Bilinear programming feasibility]\label{prob:BP}
> Let $A_{k},B_{k},C_{k}\in\mathbb{Q}^{n\times n}$ and $\alpha_{k},\beta_{k},\gamma_{k}\in\mathbb{Q}$ for each $k=1,\dots,n$.
> It is NP-hard to decide if  inequalities:
> \begin{equation}%
> \begin{cases}
> \mathbf{y}^{\top}A_{i}\mathbf{z}\leq\alpha_{k}, & i=1,\dots,n;\\
> \mathbf{x}^{\top}B_{j}\mathbf{z}\leq\beta_{k}, & j=1,\dots,n;\\
> \mathbf{x}^{\top}C_{k}\mathbf{y}\leq\gamma_{k}, & k=1,\dots,n;
> \end{cases}
> \label{eq:BP}%
> \end{equation}
> define a nonempty subset of $\mathbb{R}^{n}$ (resp. $\mathbb{C}^{n}$).
> \end{conjecture}
>
> \begin{conjecture}[Bilinear least squares]\label{prob:BLS}
> Given $3n$ coefficient matrices
> $A_{k},B_{k},C_{k}\in\mathbb{Q}^{n\times n}$ and $\alpha_{k},\beta_{k},\gamma_{k}\in\mathbb{Q}$, $k=1,\dots,n$, the bilinear least squares problem:
> \begin{equation}
> \min_{\mathbf{x},\mathbf{y},\mathbf{z}\in\mathbb{R}^{n}}\sum\nolimits_{k=1}^{n}(\mathbf{x}^{\top}A_{k}\mathbf{y}-\alpha_{k})^{2}+(\mathbf{y}^{\top}B_{k}\mathbf{z}-\beta_{k})^{2}+(\mathbf{z}^{\top}C_{k}\mathbf{x}-\gamma_{k})^{2}\label{eq:BLS}
> \end{equation}
> is NP-hard to approximate.
> \end{conjecture}

**Explicit phrasing disclosures:**
1. In `prob:BP` (`\eqref{eq:BP}`), the printed $\alpha_k, \beta_k$ in the first two lines are treated as the standard index typos for $\alpha_i, \beta_j$ matching $i=1,\dots,n$ and $j=1,\dots,n$, and "nonempty subset of $\mathbb{R}^n$ (resp. $\mathbb{C}^n$)" denotes the solution set $\{(\mathbf{x}, \mathbf{y}, \mathbf{z}) \in (\mathbb{R}^n)^3\}$ (resp. $(\mathbb{C}^n)^3$).
2. Over $\mathbb{C}^n$, $f(\mathbf{x},\mathbf{y},\mathbf{z}) \le \alpha$ is read in the canonical ordered sense $f(\mathbf{x},\mathbf{y},\mathbf{z}) \in \mathbb{R}$ and $f(\mathbf{x},\mathbf{y},\mathbf{z}) \le \alpha$ (matching `\eqref{tquadeq}` above it, where equalities over $\mathbb{C}$ are exact $f = 0$, not $\operatorname{Re}(f) = 0$). We do **not** claim the separate $\operatorname{Re}(f) \le \alpha$ reading here.
3. In `prob:BLS` (`\eqref{eq:BLS}`), we ensure that the global minimum is **always attained** (both on YES and NO instances, via compactness of a nonempty sublevel set and Weierstrass's theorem), and we establish **both** (a) constant-gap $0$ vs. $\ge 1/4$ (ruling out any multiplicative approximation and any additive $< 1/8$ approximation; scaling by $K$ enlarges the additive gap to $K^2/4$), and (b) strictly positive attained minimum $\mathrm{OPT} = 2$ vs. $\mathrm{OPT} \ge 2 + K^2/4$ (ruling out any polynomial-time $\rho$-factor multiplicative approximation for any constant $\rho \ge 1$, any $\mathrm{poly}(N)$-factor $\rho(N)$, and even $\rho = 2^n$ in the dimension $n$, unless $\mathrm{P}=\mathrm{NP}$).

## Answer Summary
**YES to both Conjecture 13.4 (`prob:BP`) and Conjecture 13.5 (`prob:BLS`)** via direct polynomial-time many-one reductions from 3-SAT using integer coefficient matrices $A_k, B_k, C_k \in \mathbb{Z}^{n \times n} \subset \mathbb{Q}^{n \times n}$ and integer right-hand sides $\alpha_k, \beta_k, \gamma_k \in \mathbb{Z} \subset \mathbb{Q}$ (explicitly exploiting nonzero right-hand sides, which break the homogeneous trivial-solution obstruction noted by Hillar & Lim immediately after `prob:BLS`). See [PROOF.md](file:///Users/kolin/Documents/open-math/targets/hillar-0911.1393-bilinear-bp-bls/PROOF.md) and [verify.py](file:///Users/kolin/Documents/open-math/targets/hillar-0911.1393-bilinear-bp-bls/verify.py).

## Gate 1 Novelty Receipt (`2026-12-22T20:23Z`)
- `tools/isitsolved_watch.py query --no-fail`:
  - `0911.1393`, `Hillar`, `bilinear programming feasibility`: `{}` (0 hits).
  - `Lim`, `bilinear least squares`, `bilinear programming`: 0 relevant hits.
- `tools/novelty_grep.py "0911.1393" "bilinear programming feasibility" "bilinear least squares" "Hillar" "Lek-Heng Lim" "prob:BP" "prob:BLS"`: 7 lines across 4/432 files, 0 relevant hits (only `Chillara` and `hillar-martin-del-campo-toric-complexity`).
- `tools/arxiv_fetch.py abs 0911.1393`: confirmed `0911.1393v5` (2013-07-01, *JACM* Vol. 60, No. 6, Art. 45, 2013) is the latest arXiv version and matches cached `jacm3.tex`.
- `tools/arxiv_fetch.py query`:
  - `all:"bilinear least squares" AND all:"NP-hard"`: `0` hits.
  - `all:"bilinear programming" AND all:"feasibility" AND all:"NP-hard"`: `1` hit (`2612.12958`, pooling problem zero-value check in P — unrelated).
  - `all:"Hillar" AND all:"Lim" AND all:"bilinear"`: only `0911.1393v5` itself.
- Multi-API sweep:
  - CrossRef: `10.1145/2512329` (*JACM* 2013-11); queries `"bilinear least squares" NP-hard` and `"bilinear programming feasibility"` returned 0 relevant hits.
  - OpenCitations v2 (`doi:10.1145/2512329`): HTTP `200`, `817` citations (full citation dump not individually fetched).
  - Semantic Scholar (`ARXIV:0911.1393`): HTTP `429` (residual).
  - OpenAlex: HTTP `429` cooldown (residual).
  - DataCite: `0911.1393` (`0` hits); `"bilinear least squares"` (`5` hits; checked `10.48550/arxiv.2601.13027`, *Optimality Conditions for Sparse Bilinear Least Squares Problems*, 2026 — verified below).
  - Zenodo: `0911.1393` (`0`), `"bilinear programming feasibility"` (`0`).
  - GitHub: repos `0911.1393` (`0`), `bilinear least squares NP-hard` (`0`); issues `0911.1393` only hit `lizaixi01/paper-audit-desk#3781,#3816` (Lean audit of `0911.1393v5` itself, inspected gist `65f6a290ff9183bd521030a3729c0b58` — confirms no proof of `prob:BP`/`prob:BLS`, only flags the same three phrasing notes disclosed above); top hits of `GH_issues_bls` (`44`) and `GH_issues_bp` (`172`) inspected and confirmed unrelated (`truth-mines#504`, `solved-conjectures#2026,#1712`, `atlas-lean#9200`, `problem-reductions#784`, `deep-learning-theory#919`).
  - HexagonMath (`hexagonmath.org/api/v1/works`): HTTP `200`, `0911.1393` (`0` hits), `bilinear` and `Hillar` unrelated.
  - HAL: HTTP `200`, `0` hits (`HAL_bls` and `HAL_bp`).
  - Figshare (POST): HTTP `200`, `0` hits for `bilinear least squares NP-hard`, 5 unrelated theses/datasets for `bilinear programming feasibility`.
- `search_web`: 0 papers claiming proofs of Conjectures 13.4 (`prob:BP`) or 13.5 (`prob:BLS`) of Hillar & Lim (2013).
- Residuals: `S2` and `OA` HTTP `429`; 817 `OCv2` citing DOIs not individually screened (left for Gate 2 cross-check).
