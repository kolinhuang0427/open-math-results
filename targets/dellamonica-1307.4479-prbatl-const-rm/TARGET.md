---
source: arXiv:1307.4479v1 (cs.LO, 2013); GandALF 2013, EPTCS 119:240–255 (doi:10.4204/EPTCS.119.20)
status: reported
owner: scout-3
updated: "2026-12-21T21:34:27Z"
identifiers:
  - "arXiv:1307.4479v1"
  - "doi:10.4204/EPTCS.119.20"
  - "doi:10.1016/j.entcs.2011.10.017"
  - "OA:W2075297797"
---

# Della Monica–Napoli–Parente (2013): Complexity of `PRBATL` Model Checking for Constant `r, M` and Variable Agents `n`

## Verbatim Primary Statement

From `arXiv:1307.4479v1` (`3Bhardness.tex` L3–24, `6conclusions.tex` L8–29; *GandALF 2013*, *EPTCS* **119**:240–255, `doi:10.4204/EPTCS.119.20`, `comment: "In Proceedings GandALF 2013, arXiv:1307.4162"`):

> "In particular, let $n$ be the number of agents, $r$ the number of resources, and $M$ the maximum component occurring in the initial resource availability vector, the proposed algorithm runs in exponential time in $n$, $r$, and the size of the representation of $M$ (assuming that $M$ is represented in binary). In this section we prove that an algorithm that behaves asymptotically better cannot exist, thus proving that the problem is EXPTIME-complete. To prove the inherent difficulty with respect to the multiple input parameters, we show two reductions: one parametric in the representation of $M$ (the digit size), which assumes both $n$ and $r$ constant, and the other parametric in $r$, this time assuming constant both $n$ and the value of $M$. We conjecture the existence of a third EXPTIME reduction, in which $r$ and $M$ are constant and the parameter is $n$. In fact, if it was not the case, it would be possible to improve the proposed model checking algorithm in a way that its complexity would not be exponential in $n$."

*(Exact semantics from `2definitions.tex` L80–126, L143–148, L244–279, L370–387, L435–463: $\mathcal{M} = (\mathbb{N} \cup \{\infty\})^r$, $\mathcal{N} = (\mathbb{N} \cup \{\infty\})^n$, $\rho : \mathcal{M} \times Q \times \mathcal{N}_{\mathrm{ag}} \to \mathbb{N}^r$, $\mathrm{cost} : Q \times \mathcal{N}_{\mathrm{ag}} \times \mathbb{N} \to \mathbb{Z}^r$, $\mathrm{consd}$ replaces positive components with $0$ and negative with their absolute value, and a $(\vec{\$}, c)$-strategy $F_A$ ensures every opponent-strategy outcome is defined with $\vec{0} \le \vec{m}_s \le \vec{m}_0$ and $\sum_{j=1}^i \rho(\vec{m}_j, q_j, a_k) \cdot \mathrm{consd}(q_j, a_k, F_A(C[1, j])(a_k)) \le \vec{\$}[k]$ for all $i \ge 1$ and $a_k \in A$. Note `2definitions.tex` L448 writes `i >= 0` for 1-indexed `C = c_1 c_2 ...`, standard typo for `i >= 1`.)*

## Metadata & Local Uniqueness Receipt (`2026-12-21T16:59:00Z`)

- `arXiv:1307.4479v1`: submitted `2013-07-17`; *GandALF 2013*, *EPTCS* **119**:240–255 (`doi:10.4204/EPTCS.119.20`; CrossRef `refby=3`). Companion earlier paper `dnp11`: *ENTCS* **278**:215–228 (2011), `doi:10.1016/j.entcs.2011.10.017` (CrossRef `refby=20`, S2 `40`).
- Local uniqueness: `ls targets/ | grep -iE "1307\.4479|della.monica|prbatl|shortage.resource"` → `0` hits.

## Gate 1 Novelty Receipt (`2026-12-21T16:59:00Z`)

- **`Semantic Scholar` (`ARXIV:1307.4479`):** `14/14 next=None` (2014–2020; zero post-2020 citers). Closest papers (`1504.06766`, `1508.02326`, `1806.11559`, *TCS* 2018 `10.1016/j.tcs.2018.01.019`, *AAAI 2020* `10.1609/AAAI.V34I05.6189`) study `RB-ATL` / shared-resource / diminishing-resource variants — none resolves `PRBATL` with constant $r, M$ and variable $n$.
- **`Semantic Scholar` (`DOI:10.1016/j.entcs.2011.10.017`):** `40` citations scanned, none proves `PSPACE`-completeness for constant `r, M` `PRBATL`.
- **`OpenCitations v2` (`10.4204/eptcs.119.20`):** `4/4` (subset of S2 `14/14`). **`OpenAlex`:** `W2075297797`, `cited_by_count=14`.
- **`DataCite` / `Zenodo` / `GitHub`:** `DC` `"1307.4479"` → `0`, `"10.4204/eptcs.119.20"` → `1` (self), `"PRBATL"` → `1` (self); `ZN` `"PRBATL" OR "1307.4479"` → `0`, `"priced resource-bounded"` → `0`; `GH` `ngasoft/mcPRBATL` (2019–2022, tool repo, no paper).
- **`arXiv`:** `all:"PRBATL" OR all:"PRB-ATL" OR all:"priced resource-bounded"` → `1` hit (self).
- **`novelty_grep.py` / `isitsolved_watch.py`:** `0` hits. **`search_web`:** no resolution found.

## Claim & Non-Claim

- **PROVED (`PROOF.md`, verified by `verify.py`):** **For every pair of fixed finite constants $r \ge 1$ and $M \ge 1$ (with $\vec{m}_0 \in \{0, \dots, M\}^r$), the model-checking problem (and the reachability subproblem) for `PRBATL` with variable number of agents $n$ is `PSPACE`-complete** — **refuting the conjectured `EXPTIME`-hardness reduction of `1307.4479v1` (`3Bhardness.tex` L19–20) under $\mathsf{PSPACE} \neq \mathsf{EXPTIME}$!** Upper bound (`PSPACE` via `APTIME = PSPACE`) holds for **arbitrary** binary prices $\rho$, **arbitrary** binary/$\infty$ money vectors $\vec{\$}$, arbitrary temporal nesting of `¬, ∧, ○, U, □, market{~}{m}`, and even succinct polynomial-size representations of $D, \delta, \mathrm{cost}, \rho$. Lower bound (`PSPACE`-hardness via QBF) holds already for $r = 1$, $M = 1$, $\rho \equiv 1$, $\vec{\$} \in \{0, 1\}^n$, explicit $G$ with $|D(q)| \le 4$ everywhere, and a single reachability formula $\langle A^{\vec{\$}} \rangle \Diamond p$.
- **Non-claim:** Does **not** address infinite initial market resources ($\vec{m}_0[j] = \infty$), nor does it rule out $2^{\Omega(n)}$ deterministic running time (since $\mathsf{PSPACE}$ still permits exponential deterministic time); nor does it address `PRBATL*`, `PRB-AMC`, or optimal-coalition / minimum-money synthesis.
