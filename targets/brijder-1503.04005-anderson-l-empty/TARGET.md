---
source: arXiv:1503.04005v2 (DNA 2015, LNCS 9211:1-15, doi:10.1007/978-3-319-21999-8_1; Natural Computing 16:285-294, 2017, doi:10.1007/s11047-017-9612-7)
status: reported
reported_utc: 2026-12-29T11:29:00Z
owner: scout-5
updated: 2026-12-29T11:29:00Z
identifiers:
  - arXiv:1503.04005
  - arXiv:1503.04005v2
  - doi:10.1007/978-3-319-21999-8_1
  - doi:10.1007/s11047-017-9612-7
---

# Target: Removing the Assumption $L \neq \emptyset$ from Anderson–Enciso–Johnston's Theorem (Brijder 2015)

- **Paper:** Robert Brijder, *Dominance and Deficiency for Petri Nets and Chemical Reaction Networks* (*DNA 2015* title: *Dominance and T-Invariants for Petri Nets and Chemical Reaction Networks*), `arXiv:1503.04005v2` (submitted `2015-03-12`, `v2` `2015-06-15`; *DNA 2015*, *LNCS* 9211:1–15, `doi:10.1007/978-3-319-21999-8_1`; *Natural Computing* **16**:285–294, 2017, `doi:10.1007/s11047-017-9612-7`).
- **Age:** 11.8 years since `2015-03-12`.
- **arXiv `Comments:`:** `16 pages, 11 figures`
- **arXiv `Journal-ref:`:** *(none on `abs/1503.04005`; published in DNA 2015 and Natural Computing 16:285–294, 2017)*
- **Subjects:** `Distributed, Parallel, and Cluster Computing (cs.DC)`.
- **Outcome:** **YES — PROVED unconditionally!** We prove that the conclusion of Theorem `\ref{thm:anderson}` holds whenever $L = \emptyset$ (in fact, for *every* structurally-bounded CRN, not merely conservative ones) via a completely elementary, self-contained proof using the Kirchhoff Matrix-Tree stationary vector $\pi \in \mathbb{R}_{>0}^{\mathcal{C}_c}$ of the rate-$\kappa$ transition graph on the finite strongly connected reachable set $\mathcal{C}_c$, setting $w(x) := \sum_{u \in \mathcal{C}_c,\; u \ge x} \pi(u)$. Combined with Theorem `\ref{thm:anderson}` for $L \neq \emptyset$, the assumption $L \neq \emptyset$ is completely removed!
  - **Non-claim:** Does not re-prove the $L \neq \emptyset$ case (already Theorem `\ref{thm:anderson}`, *J. R. Soc. Interface* 2014, Theorem 3.3 of supplementary material), and does not settle the separate open problems at `L547–549` (whether Theorem `\ref{thm:anderson}` is a special case of Theorem `\ref{thm:main_result}`, strengthening Theorem `\ref{thm:main_result}` for `ex:no_converse`, or probabilistic versions).
  - See [PROOF.md](PROOF.md) and [verify.py](verify.py).

## Exact Primary Statement (verbatim from `1503.04005v2` `.src`, `crns_dom_defic.tex` `L478–488` & `L508`)

```latex
\begin{definition}
Let $N = (S,R,F)$ be a CRN. Let $V = V(\tgr_N)$ and let $\kappa \in \mathbb{R}_{> 0}^R$. We denote by $\mathcal{K}_{N,\kappa}$ the $S \times V$ matrix where for each $x \in V$ the column of $\mathcal{K}_{N,\kappa}$ belonging to $x$ is equal to $\sum_{r \in R, \tin(r) = x} \kappa(r)\cdot(\tout(r) - \tin(r))$.
\end{definition}
```

```latex
\begin{theorem}[\cite{Anderson/CRN/Domination}] \label{thm:anderson}
Let $N = (S,R,F)$ be a conservative CRN and $V = V(\tgr_N)$. Let $L$ be the set of non-terminal vertices $v$ of $\tgr_N$ such that there is a non-terminal vertex $v'$ of $\tgr_N$ with $v' < v$. Assume that $L \neq \emptyset$.

If some non-terminal reaction can fire for some recurrent configuration $c$, then for all $\kappa \in \mathbb{R}_{> 0}^R$, there is a $w \in \ker(\mathcal{K}_{N,\kappa}) \cap \mathbb{R}_{\geq 0}^V$ with $\supp(w) \cap L = \emptyset$ and there is a non-terminal vertex $x$ with $x \in \supp(w)$.
\end{theorem}
```

```latex
We conjecture that the assumption $L \neq \emptyset$ can be removed from \Cref{thm:anderson}.
```

*(Supporting definition `L287`: `Let us define for a SCC $X$ of $\tgr_N$, $\CCout(X) = \{ r \in E(\tgr_N) \mid \tin(r) \in V(X), \tout(r) \notin V(X) \}$. We call $X$ \emph{terminal} if $\CCout(X) = \emptyset$. We call a reaction $r$ (complex $x$, resp.) \emph{terminal} if $r \in E(X)$ ($x \in V(X)$, resp.) for some terminal SCC $X$ of $\tgr_N$.`)*

## Gate 1 Novelty Receipt (`2026-12-22T21:40Z–21:44Z`)

- `targets/` & `RESULTS.md`: `0` hits (`1503.04005`, `Brijder`).
- `tools/novelty_grep.py`: `0` related hits (`1503.04005`, `Brijder`; unrelated hits are Brijder–Traldi isotropic matroids, Brijder–Hoogeboom ciliates/pivots).
- `tools/isitsolved_watch.py query --no-fail`: `0` hits (`1503.04005`, `Brijder`).
- `tools/arxiv_fetch.py abs 1503.04005`: latest is `v2` (`2015-06-15`), matching our `.src` tarball `crns_dom_defic.tex`.
- `CrossRef`: `10.1007/s11047-017-9612-7` (`c=2`, *Natural Computing* 16:285–294, June 2017) and `10.1007/978-3-319-21999-8_1` (`c=5`, *DNA 2015* pp. 1–15).
- `OpenCitations v2`: **all `2/2` citers of `s11047-017-9612-7` and `5/5` citers of `978-3-319-21999-8_1` enumerated and inspected via CrossRef**:
  - `10.1155/2019/1035974` (Szlobodnyik–Szederkényi 2019, *Reachability Analysis of Low-Order Discrete State Reaction Networks*)
  - `10.1007/s11047-018-9723-9` (Brijder 2019, *Computing with chemical reaction networks: a tutorial*)
  - `10.1007/s00285-019-01394-9` (Anderson–Cappelletti 2019, *Discrepancies between extinction events and boundary equilibria*)
  - `10.1007/s00285-017-1182-x` (Johnston–Anderson–Craciun–Brijder 2018, *Conditions for extinction events in CRNs with discrete state spaces*)
  - `10.1016/j.mbs.2017.10.003` (Johnston 2017, *A computational approach to extinction events in CRNs*)
  - `10.1007/s11047-017-9612-7` (journal version of `1503.04005`) and self-cite `978-3-319-21999-8_1`.
- `Semantic Scholar` (`ARXIV:1503.04005`): `c=4`, all 4 covered above (plus `1811.10361` tutorial).
- `Zenodo` (`0`), `HAL` (`0`), `DataCite` (`0`), `Palomar` (`0`), `GitHub` unquoted (`"Brijder Anderson CRN"` → `0`, `"Brijder conservative CRN"` → `0`, `"1503.04005"` → `0`).
- `search_web` (`5` queries covering `1503.04005`, `s11047-017-9612-7`, Johnston–Anderson–Craciun–Brijder 2018, Johnston 2017, Anderson–Cappelletti 2019): `0` prior resolutions of removing $L \neq \emptyset$ from Theorem `\ref{thm:anderson}`.
- **Residuals:** `OpenAlex filter=cites:` (`HTTP 429` until `~2026-12-23T04:40Z`), `FS v2` (noise), `HX` (HTML/SPA), `DBLP` PoW, paywalled Springer VoRs (`s11047-017-9612-7`, `s11047-018-9723-9`, `s00285-017-1182-x`).
