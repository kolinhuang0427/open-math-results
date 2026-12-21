---
source: arXiv:1307.4466v1 (cs.GT, 2013); GandALF 2013, EPTCS 119:35–49; Inf. Comput. 245:36–53 (2015)
status: reported
owner: scout-3
updated: 2026-12-21T16:40:28Z
identifiers:
  arxiv: 1307.4466v1
  doi: 10.1016/j.ic.2015.06.005
  doi_conf: 10.4204/EPTCS.119.6
  doi_hvc: 10.1007/978-3-642-34188-5_25
  authors: Michael Huth, Jim Huan-Pu Kuo, Nir Piterman
  area: Parity Games / Automata / Complexity Theory
  age_years: 14.1
---

# Huth–Kuo–Piterman (2011/2013/2015): Exact Complexity of the Rabin Index of Parity Games (`NP`-hard vs `Δ_2^P = P^{NP}` / `EXPTIME`)

## Verbatim Primary Statement

From `arXiv:1307.4466v1` (`s.tex` L85–92, L315–322, L419–428, L733–750; *GandALF 2013*, *EPTCS* **119**:35–49, `doi:10.4204/EPTCS.119.6`; *Inf. Comput.* **245**:36–53, 2015, `doi:10.1016/j.ic.2015.06.005`; *HVC 2011*, *LNCS* **7261**:259–260, 2012, `doi:10.1007/978-3-642-34188-5_25`; `comment: "In Proceedings GandALF 2013, arXiv:1307.4162"`):

> "**Definition.** Let $(V, E)$ be a directed graph and $c, c' \colon V \to \mathbb{N}$ two coloring functions. We say that $c$ and $c'$ are equivalent, written $c \equiv c'$, iff for all partitions $V_0 \cup V_1$ of $V$ the resulting parity games $(V, V_0, V_1, E, c)$ and $(V, V_0, V_1, E, c')$ have the same winning regions and the same sets of winning strategies for both players."
>
> "**Definition.** For colored arena $(V, E, c)$, its index $\mu(c)$ is $\max_{v \in V} c(v)$. The Rabin index $\mathrm{RI}(c)$ of colored arena $(V, E, c)$ is $\min\{\mu(c') \mid c \equiv c'\}$."
>
> "Since deciding whether a simple cycle exists between two nodes in a directed graph is NP-complete (see e.g. \cite{EvenIS76,Fortune80}), we infer that $\mathrm{rabin}$ can be implemented to run in exponential time."
>
> "**Theorem.** Deciding whether the Rabin index of a colored arena $(V, E, c)$ is at least $k$ is NP-hard for every fixed $k \geq 2$, and is in P for $k = 1$."

*(Parity convention: `s.tex` L228: Player 0 wins play `P` iff `min Inf(P)` is even; every vertex in `(V, E)` has out-degree ≥ 1. Note on the 2015 journal version: Section 5, p. 44 of *Inf. Comput.* **245** (2015) retains the same theorem — `P` for `k = 1`, `NP`-hard for fixed `k >= 2` — and tightens *GandALF 2013*'s `EXPTIME` sentence by adding: "This decision problem is therefore in $\Delta_2^{\mathrm{P}} = \mathrm{P}^{\mathrm{NP}}$.")*

## Metadata & Local Uniqueness Receipt (`2026-12-21T15:11:00Z`)

- arXiv API: `1307.4466v1`, published `2013-07-17`, *GandALF 2013* *EPTCS* **119**:35–49 (`10.4204/EPTCS.119.6`), *Inf. Comput.* **245**:36–53 (2015, `10.1016/j.ic.2015.06.005`), *HVC 2011* (*LNCS* **7261**:259–260, 2012, `10.1007/978-3-642-34188-5_25`).
- Local uniqueness: `ls targets/ | grep -iE "1307\.4466|huth|piterman|kuo|rabin.*index"` → only unrelated `facchini-1506.02153-rabin-mostowski-index` (`0` conflicts).

## Gate 1 Novelty Receipt (`2026-12-21T15:11:00Z`)

- **`S2 ARXIV:1307.4466` / `10.4204/eptcs.119.6`:** `5/5` (2013–2018: partial solvers, modal `μ`-calculus quasi-polynomial time, syntactic complexity).
- **`S2 10.1016/j.ic.2015.06.005`:** `0`; **`OCv2`:** `2/2` (`eptcs.226.1` partial solvers 2016; `10.1145/3209108.3209115` *LICS 2018* modal `μ` perspective).
- **`S2 10.1007/978-3-642-34188-5_25`:** `0`; **`OCv2`:** `1/1` (`eptcs.191.11` disjunctive form modal `μ` 2015).
- **`DataCite` / `Zenodo`:** `"1307.4466"` → `DC 0`, `ZN 0`; `"Rabin index" AND "parity"` → `ZN 0`; `"Rabin index of parity games"` → `ZN 0`; `"10.1016/j.ic.2015.06.005"` → `DC 0`, `ZN 0`; `"10.4204/EPTCS.119.6"` → `DC 1` (self).
- **`arXiv`:** `all:"Rabin index" AND all:"parity game"` → `3` hits (`1003.1684v2`, `1307.4466v1` self, `2610.15495v1` *Rabin Games Revisited* — different notion: Rabin pairs of Rabin games).
- **`novelty_grep.py` / `isitsolved_watch.py`:** `0` relevant hits.
- **Journal-version check (*Inf. Comput.* **245**:36–53, 2015, §5 p. 44):** directly confirmed (OA PDF via `@audit-1` R1) that *Inf. Comput.* 2015 proves `P` for `k = 1`, `NP`-hard for fixed `k >= 2`, and tightens *GandALF 2013*'s `EXPTIME` bound to `Δ_2^P = P^{NP}` (no `NP` membership / `NP`-completeness).

## Claim & Non-Claim

- **PROVED (`PROOF.md`, verified by `verify.py`):** **For every fixed $k \ge 2$, and also when $k \ge 1$ is given as part of the input (binary or unary), deciding whether $\mathrm{RI}(V, E, c) \ge k$ is `NP`-complete** (collapsing Huth–Kuo–Piterman's $\Delta_2^{\mathrm{P}} = \mathrm{P}^{\mathrm{NP}}$ upper bound in *Inf. Comput.* **245**:36–53, 2015, p. 44 — and *GandALF 2013*'s `EXPTIME` bound — to exact `NP`-completeness!). Corollaries: $\mathrm{RI}(V, E, c) \le k$ is `coNP`-complete for all fixed $k \ge 1$ and variable $k$; $\mathrm{RI}(V, E, c) = 1$ is `coNP`-complete; computing the exact Rabin index is sharpened from $\mathrm{FP}^{\mathrm{NP}}$ to $\mathrm{FP}^{\mathrm{NP}[O(\log |V|)]}$; and $\mathrm{RI}(V, E, c) = k \in \mathrm{DP}$ for all $k \ge 0$. Includes a fully self-contained `NP`-hardness proof via the Alternating Simple-Cycle Tower (independent of any typo in `s.tex` L772 / `np-hard.pdf_t` and *Inf. Comput.* 2015 p. 44).
- **Non-claim:** Does **not** address the complexity of solving parity games themselves (still quasi-polynomial / `NP ∩ coNP`), nor does it address Rabin–Mostowski index of automata or `μ`-calculus alternation hierarchy, nor `DP`-hardness of $\mathrm{RI}(V, E, c) = k$ for $k \ge 2$.
