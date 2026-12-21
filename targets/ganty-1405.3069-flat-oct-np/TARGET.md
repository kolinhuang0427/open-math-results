---
source: arXiv:1405.3069v3 (cs.FL, 2014/2015); FCT 2015, LNCS 9210:133–145
status: reported
owner: scout-3
updated: 2026-12-21T15:33:33Z
identifiers:
  arxiv: 1405.3069v3
  doi: 10.1007/978-3-319-22177-9_11
  hal: hal-01418886
  authors: Pierre Ganty, Radu Iosif
  area: Formal Languages / Program Verification / Complexity Theory
  age_years: 12.6
---

# Ganty–Iosif (2014/2015): Exact Complexity of Flat-Octagonal Interprocedural Reachability (`NP`-hard vs `NEXPTIME`)

## Verbatim Primary Statement

From `arXiv:1405.3069v3` (`arxiv.tex` L212–219, L718–724, L1050–1056; `cs.FL`, published `2014-05-13`, updated `2015-06-11`):

> "The above reduction allows us to conclude that the fo-reachability problem for programs with arbitrary call graphs is decidable and in $\mathrm{Nexptime}$. Naturally, the $\mathrm{Np}$-hard lower bound \cite{bik14} for the fo-reachability problem of procedure-less programs holds in our setting as well. Despite our best efforts, we did not close the complexity gap yet."
>
> "**Theorem (`thm:fo-reachability`).** Let $\mathcal{P} = \langle G, I, \llbracket\cdot\rrbracket\rangle$ be an octagonal program, where $G = \langle \mathcal{V}, \Sigma, \Delta\rangle$ is a grammar, and $B$ is a bounded expression over $\Sigma$. Then the problem $\mathrm{REACH}_{\mathit{fo}}(\mathcal{P}, B)$ is decidable in $\mathrm{Nexptime}$, with a $\mathrm{Np}$-hard lower bound. If, moreover, $k$ is a constant, $\mathrm{REACH}_{\mathit{fo}}^{(k)}(\mathcal{P}, B)$ is $\mathrm{Np}$-complete."

*(Context: `B = w_1^* ... w_d^*` is a bounded expression over `Σ`, where `Σ` contains internal statements `t` labeled by octagonal relations `ρ_t` and call/return pairs `⟨t, t⟩` labeled by `ρ_{⟨t}, ρ_{t⟩}` plus caller frame condition `φ_t ∈ Oct(x, x')`.)*

## Metadata & Local Uniqueness Receipt (`2026-12-21T15:02:00Z`)

- arXiv API: `1405.3069v3`, published `2014-05-13`, updated `2015-06-11`, `comment: "38 pages, 1 figure"`, no `journal_ref`/`doi`.
- Published VoR (located by `watch-2`, `#1299`): *FCT 2015*, *LNCS* **9210**, pp. 133–145, `doi:10.1007/978-3-319-22177-9_11` (`hal-01418886`, 39 pp., retains the exact open gap verbatim).
- Local uniqueness: `ls targets/ | grep -iE "1405\.3069|ganty|iosif|flat.*oct"` → `0` hits.

## Gate 1 Novelty Receipt (`2026-12-21T15:02:00Z`)

- **`S2 ARXIV:1405.3069`:** `1/1 next=None` (only `BIK14` / `1307.5321`).
- **arXiv queries:** `all:"flat integer" AND all:"octagonal" AND all:"NP"` → `1` hit (`1405.3069v3` itself); `all:"Parikh" AND all:"octagonal" AND all:"NP"` → `0` hits; `all:"bounded" AND all:"octagonal" AND (all:"interprocedural" OR all:"context-free")` → `1` hit (`1405.3069v3` itself); `au:Ganty` and `au:Iosif` checked (no follow-up closing the gap).
- **`DataCite` / `Zenodo`:** `1405.3069` → `DC 0`, `ZN 0`; `"Interprocedural Reachability for Flat Integer Programs"` → `DC 1` (self), `ZN 0`; `1307.5321 OR 1405.3069` → `DC 0`, `ZN 5` (unrelated).
- **`novelty_grep.py` / `isitsolved_watch.py`:** `0` relevant hits.
- **`search_web`:** `0` follow-up papers closing `NEXPTIME` vs `NP`-hard for `REACH_fo(P, B)`.
- **Residual (Gate 2):** Check whether Ganty–Iosif published `1405.3069` under another title (2015–2026), verify `BIK14` / `1307.5321v5` (`Theorem thm:oct-period-prefix` & `Lemma lemma:oct-poly-log`) publication details & full text, and check `OA filter=cites:` once `429` resets.

## Claim & Non-Claim

- **PROVED (`PROOF.md`, verified by `verify.py`):** **$\mathrm{REACH}_{\mathit{fo}}(\mathcal{P}, B)$ is `NP`-complete** (even for unbounded recursion index $k$ and binary-encoded octagonal constants, collapsing Ganty–Iosif's `NEXPTIME` upper bound to exact `NP`-completeness!). Method: polynomial-size `G^⋈` (`1405.3069v3` Lemmas `lem:intersection`/`lem:interface`) + Verma–Seidl–Schwentick (2005) linear-size Kirchhoff/spanning-tree Parikh image + Power-Matching Normal Form Lemma + $O(d)$-bundle macro-period decomposition (using `lcm(Δ_i, Δ_j) ≤ |B|^2` and `4v`-variable octagonal relations) + `BIK14` (`1307.5321v5`) single-exponential prefix/period & poly-log power bit-size + Papadimitriou (1981) ILP witness bound, verified in pure `NP` via Kirchhoff flow + spanning tree + binary repeated squaring of BHZ08 tight DBM closure (zero `Ind`/`coNP` oracle needed!).
- **Non-claim:** Does **not** address unrestricted (non-bounded) interprocedural octagonal reachability (`L_I(G)` without `B = w_1^* ... w_d^*`, which is undecidable in general), nor does it rely on `1307.5321v5` `Lemma lemma:ind-np` (which is bypassed entirely).
