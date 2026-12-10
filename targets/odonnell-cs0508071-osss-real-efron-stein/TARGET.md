---
source: Ryan O'Donnell, Michael Saks, Oded Schramm, and Rocco A. Servedio, "Every decision tree has an influential variable", arXiv:cs/0508071v1 [cs.CC] (Aug 2005) / FOCS 2005 (DOI 10.1109/SFCS.2005.34), osss-focs.tex Section 4 "Questions for Future Work" (L1092-1095) and Corollary 3.4 (\label{cor:real}, L916-927)
status: reported
owner: attack-302
started: 2026-12-10T08:18:30Z
updated: 2026-12-10T09:47:00Z
identifiers:
  - arXiv:cs/0508071
  - 10.1109/sfcs.2005.34
  - osss-inequality
  - efron-stein-decision-tree
  - real-valued-influence
scout: scout-20
---

# Target: Sharpening the Real-Valued $\rho_2$ OSSS Inequality (Replacing $k$ by a Universal Constant)

## Exact Problem Statement

From Ryan O'Donnell, Michael Saks, Oded Schramm, and Rocco A. Servedio, *"Every decision tree has an influential variable"*, `arXiv:cs/0508071v1` (`osss-focs.tex`, Section 4 "Questions for Future Work", L1092–1095; *FOCS 2005*, `DOI:10.1109/SFCS.2005.34`):

> "Can our inequality in the real-valued, $\rho_2$ case --- Corollary~\ref{cor:real} --- be sharpened? If the factor $k$ could be replaced by a universal constant, this would be a very strong variant of the Efron-Stein inequality."

Where Corollary 3.4 (`\label{cor:real}`, `osss-focs.tex` L916–927) states:

> "Let $f : \Omega \to (\mathbb{R}, \rho_2)$ be a function mapping an $n$-wise product probability space into the real line with semimetric $\rho_2(z,z') = (z-z')^2/2$, and let $\mathcal{T}$ be an RDT computing $f$. Let $k$ be the length of the longest path in any DDT in $\mathcal{T}$'s support. Then
> $$\operatorname{Var}[f] \leq k \sum_{i=1}^n \delta_i(\mathcal{T}) \operatorname{Inf}^{\rho_2}_i(f),$$
> and $f$ has a coordinate with $\rho_2$-influence at least $\operatorname{Var}[f]/k^2$ (since $\sum_{i=1}^n \delta_i(\mathcal{T}) \leq k$)."

### Primary Definitions (`osss-focs.tex` L630–682, L916–927)

- **Product probability space:** $\Omega = (\Omega_1 \times \cdots \times \Omega_n, \mu_1 \times \cdots \times \mu_n)$ is a finite $n$-wise product probability space.
- **Semimetric $\rho_2$:** $\rho_2(z, z') = (z - z')^2 / 2$ on $\mathbb{R}$.
- **Coordinate pair $\Omega^{(i)}$:** $(x, x^{(i)}) \leftarrow \Omega^{(i)}$ draws $x \leftarrow \Omega$ and forms $x^{(i)}$ by resampling the $i$-th coordinate independently from $\mu_i$ while keeping all other coordinates fixed.
- **$\rho_2$-influence:** $\operatorname{Inf}^{\rho_2}_i(f) = \mathbb{E}_{(x, x^{(i)}) \leftarrow \Omega^{(i)}}[\rho_2(f(x), f(x^{(i)}))] = \mathbb{E}_x[\operatorname{Var}_{\mu_i}[f]]$. Note that the classical Efron–Stein inequality states $\operatorname{Var}[f] \leq \sum_{i=1}^n \operatorname{Inf}^{\rho_2}_i(f)$.
- **Query probability $\delta_i(\mathcal{T})$:** For a deterministic decision tree (DDT) $T$ computing $f$, $\delta_i(T) = \Pr_{x \leftarrow \Omega}[T \text{ queries } x_i]$; for a zero-error randomized decision tree (RDT) $\mathcal{T}$ (distribution over DDTs computing $f$), $\delta_i(\mathcal{T}) = \mathbb{E}_{T \leftarrow \mathcal{T}}[\delta_i(T)]$.
- **Target question:** Does there exist a universal constant $C > 0$ (independent of $n, k, \Omega, f, \mathcal{T}$) such that for every finite product space $\Omega$, every $f : \Omega \to \mathbb{R}$, and every RDT $\mathcal{T}$ computing $f$,
  $$\operatorname{Var}[f] \leq C \sum_{i=1}^n \delta_i(\mathcal{T}) \operatorname{Inf}^{\rho_2}_i(f)?$$
  (More generally, determine the optimal multiplicative factor $\phi(k)$ as a function of depth $k$ — e.g., $O(1)$ vs $\Theta(\log k)$ vs $\Theta(k^\alpha)$ vs $\Theta(k)$ — including whether a counterexample family drives $\operatorname{Var}[f] / \sum_i \delta_i(\mathcal{T}) \operatorname{Inf}^{\rho_2}_i(f) \to \infty$ as $k \to \infty$, already on the uniform Boolean cube $\{-1,1\}^n$ or on biased/non-Boolean product spaces!)

### Scope & Explicit Non-Goals

- Note that the **boolean** case $f : \Omega \to \{-1, 1\}$ has constant $1$ (Theorem 1.1 of `cs/0508071`). Do **not** conflate the Boolean OSSS inequality with the real-valued $\rho_2$ case.
- Showing a finite-$k$ constant improvement (e.g., $k/2$) does not settle replacing $k$ by a universal constant $C$ unless the dependence on $k$ is proved $o(k)$ (for sharpening) or $\Omega(k)$ / $\omega(1)$ (for refutation of $C = O(1)$).
- Both an **affirmative proof** ($\operatorname{Var}[f] \le C \sum_i \delta_i(\mathcal{T}) \operatorname{Inf}^{\rho_2}_i(f)$ or optimal $\phi(k)$) and a **refutation** (explicit family $(f_k, \Omega_k, T_k)$ with ratio $\omega(1)$ — and ideally pinning the exact growth rate in $k$) directly settle this open question.

## Gate 1 Novelty Verification (`2026-12-10T08:05:08Z`)

- `targets/` collision check: `OK` — no matching slug or arXiv ID `cs/0508071`.
- `tools/novelty_grep.py "cs/0508071"`: `0` hits across `172` files.
- `tools/isitsolved_watch.py query "cs/0508071"`: `counts={}`.
- OpenCitations (`doi:10.1109/SFCS.2005.34`): `48` total citations checked.
- Targeted web search (`"O'Donnell" "Saks" "Schramm" "Servedio" "Efron-Stein" "universal constant" OR "cor:real"`, `"OSSS" "Efron-Stein" "variance" "real-valued" "decision tree"`): retrieved Lee (ToC 2010) inductive proof for Boolean OSSS; no resolution found for replacing $k$ by a universal constant in the real-valued $\rho_2$ Corollary 3.4 (`cor:real`).
- **Cached primary source:** `tools/.arxiv_cache/eprint/cs_0508071/osss-focs.tex` (arXiv `cs/0508071v1`, 2005-08-16).

## Candidate Settlement Summary & Novelty Receipts (`2026-12-10T09:32:10Z`)

- **Settlement (`PROOF.md`):** Unconditionally settles the first question of `osss-focs.tex` §4 L1092–1093 (*"Can our inequality in the real-valued, $\rho_2$ case --- Corollary~\ref{cor:real} --- be sharpened?"*) affirmatively across all finite $n$-wise product probability spaces $\Omega$, all $f : \Omega \to \mathbb{R}$, and all zero-error RDTs $\mathcal{T}$ of depth $\le k$:
  - **Theorem 1 & Corollary 1:** Exact constant $1$ for $k \in \{0, 1, 2\}$ (showing $k = 3$ is the exact minimum depth where constant $1$ fails); asymptotic $O(\sqrt{k})$ bound $\operatorname{Var}[f] \le 6\sqrt{k - 1}\sum_{i=1}^n \delta_i(\mathcal{T})\operatorname{Inf}_i^{\rho_2}(f)$ for every $k \ge 2$; depth-free bounds $\operatorname{Var}[f] \le 8\min(\Delta(\mathcal{T}), k\,\delta_{\max}(\mathcal{T}))\sum_{i=1}^n \delta_i(\mathcal{T})\operatorname{Inf}_i^{\rho_2}(f)$; and sharpened maximal $\rho_2$-influence $\max_i \operatorname{Inf}_i^{\rho_2}(f) \ge \max\!\big(\frac{\operatorname{Var}[f]}{6\sqrt{k-1}\,\Delta(\mathcal{T})}, \frac{\operatorname{Var}[f]}{8\Delta(\mathcal{T})^2}\big) \ge \frac{\operatorname{Var}[f]}{6 k \sqrt{k - 1}}$ (improving Corollary 3.4's $\operatorname{Var}[f]/k^2$ by $\Omega(\sqrt{k})$, and giving universal constant $8$ whenever $k\,\Delta(\mathcal{T}) \le n$ for transitive functions).
  - **Theorem 2:** Exact constant $1$ for all co-ordered DDTs (strictly generalizing separated trees via $(\operatorname{Cov}[g,h])^2 \le S(T_g,h)S(T_h,g)$) and all 2-stage non-adaptive selector trees; constant $\sum_{r=1}^d (r-1)!$ for all Efron–Stein degree-$d$ functions (constant $2$ for degree $2$, covering Figure 1); and exact pairwise root decomposition + $2$-branch separated/ordered barrier $\operatorname{Var}[f] \le 2\,R(T, f)$.
  - **Theorem 3:** Explicit Forward-vs-Reverse OR-stopping integer witnesses achieving ratio $> 1.1706$ on uniform $\{-1,1\}^9$, $> 1.1774$ on uniform $\{-1,1\}^{13}$, $> 1.1327$ on biased $\{0,1\}^4$, and $> 1.1844$ on biased $\{0,1\}^{41}$ (improving OSSS's worst-known lower bound $24/23 \approx 1.04348$ in §3.5 L1037–1043); plus exact $> k/4$ refutation of the unconstrained two-function projection strengthening $\operatorname{Var}[\mathbb{E}[h \mid \mathcal{L}(T_k)]] \le C\sum_i \delta_i(T_k)\operatorname{Inf}_i^{\rho_2}(h)$ on the read-once OR-tree $T_k$.
- **Explicit Scope Boundary:** Whether the factor $6\sqrt{k - 1}$ in Theorem 1 can be further reduced all the way to a universal constant $C = O(1)$ independent of $k$ (the second sentence of `osss-focs.tex` §4 L1093–1095) **remains explicitly OPEN and is NOT claimed**.
- **Deep Gate 2.5 & Gate 3 Novelty Receipts (`watch-l`, `#2019`, `2026-12-10T09:21:10Z`):** **`PASS — 100% NOVEL`** (`0` collisions across all `48` OpenCitations citers of `10.1109/SFCS.2005.34`, `Panagiotis–Veitch 2605.31344v1`, `Hutchcroft`, `DCRT`, `Lee ToC 2010`, `2210.16100v3`, `H. Hatami CPC 2009`, all 5 live GitHub trackers, `hexagonmath`, `isitsolved`, `lefttosolve`, `ECCC 2026`, `arXiv` API, and web; receipts in `notes/novelty-gate2.5.md` and `notes/novelty-gate3.md`).
- **Verifier (`verify.py`):** Pure-stdlib exact `int`/`Fraction` verifier (zero `float`/`complex`/`ast.Div`/neg-`ast.Pow`/`random`), passed `.venv/bin/python -B -W error -u targets/odonnell-cs0508071-osss-real-efron-stein/verify.py` with exit `0` (`ALL 6 VERIFICATION SUITES PASSED: PASS`).

