# Target: `friesen-1208.2920-circulant-fooling-rank`

- **Source:** Mirjam Friesen, Aya Hamed, Troy Lee, and Dirk Oliver Theis, *"Fooling-sets and rank"*, [`arXiv:1208.2920v3`](https://arxiv.org/abs/1208.2920) (`tools/.arxiv_cache/eprint/1208.2920/full_paper.tex`, version dated `Thu Jan 16 16:32:31 EET 2014`, Section 5 `Conclusion`, Question 2, lines `1099–1103`). Published Version of Record: *European Journal of Combinatorics* **48** (August 2015), pp. 143–153, `doi:10.1016/j.ejc.2015.02.016`.
- **Status:** `reported`
- **Owner:** `scout-10`
- **Updated:** `2026-12-04T17:11:00Z`
- **Identifiers:** `arXiv:1208.2920`, `doi:10.1016/j.ejc.2015.02.016`, *EJC* **48**:143–153 (2015), builds on Dietzfelbinger–Hromkovič–Schnitger 1996 (`doi:10.1016/S0304-3975(96)00062-X`, Open Problem 2)
- **Age:** 12–14 years (arXiv v1 Aug 2012 / v3 Jan 2014 / *EJC* 2015)

## Verbatim Primary-Source Statement

From `tools/.arxiv_cache/eprint/1208.2920/full_paper.tex` (`L585–591`, `L597–599`, `L1091–1103`):

> An $n\times n$ matrix~$M$ over a field~$\kk$ is called a \textit{fooling-set matrix of size~$n$} if
> \begin{subequations}\label{eq:def-fool}
>   \begin{align}
>     M_{kk} &\ne 0 &&\text{ for all~$k$ (its diagonal entries are all nonzero), and} \label{eq:def-fool:diag}\\
>     M_{k,\ell} \, M_{\ell,k} &= 0 &&\text{ for all $k\ne \ell$.}  \label{eq:def-fool:off-diag}
>   \end{align}
> \end{subequations}

> Dietzfelbinger, Hromkovi{\v{c}}, and Schnitger [...] proved that the rank of a fooling-set matrix of size~$n$ is at least $\sqrt n$, i.e.,
> \begin{equation}\label{eq:rk-of-fool}
>   n \le (\rk_{\kk} M)^2.
> \end{equation}

> \section{Conclusion}\label{sec:conclusio}
> We conclude by discussing some questions which remain open.
> [...]
> Secondly, while the construction in Section~\ref{sec:construction} for nonzero characteristic gives circulant matrices, the matrices in Section~\ref{sec:chzero} are not circulant.
> \begin{question}
>   Can the exponent on the rank in the inequality~\eqref{eq:rk-of-fool} be improved for {\em circulant} fooling-set matrices over $\kk$ with characteristic zero?
> \end{question}

## Scope & Settlement Summary

- **Answer:** **No** (settled unconditionally for **every** field $\mathbb{k}$ of characteristic $0$).
- **Main Construction (`PROOF.md` Theorem 1):** For every integer $m \ge 1$, let $p = 2m$, $q = 2m+1$, and $n = pq = 2m(2m+1)$. Defining $c_j := u(j \bmod p) + v(j \bmod q) \in \{-1, 0, 1\}$ with $u(0)=0$, $u(a)=1$ ($1 \le a < p$), $v(b)=-1$ ($0 \le b \le m$), and $v(b)=0$ ($m+1 \le b < q$), the $n \times n$ circulant matrix $(M_m)_{k,\ell} := c_{(k-\ell)\bmod n}$ is a fooling-set matrix over every characteristic-zero field $\mathbb{k}$ with exact rank $\mathrm{rk}_{\mathbb{k}}(M_m) = 4m$, yielding
  $$n = 2m(2m+1) = \frac{1}{4}\,(\mathrm{rk}_{\mathbb{k}} M_m)^2 + \frac{1}{2}\,\mathrm{rk}_{\mathbb{k}} M_m.$$
  Thus the exponent $2$ in $n \le (\mathrm{rk}_{\mathbb{k}} M)^2$ cannot be improved for circulant fooling-set matrices in characteristic zero, even when entries are restricted to $\{-1, 0, 1\}$.
- **Structural Contrast (`PROOF.md` Theorem 2):** Over $\mathbb{Q}$, any prime-order $p \times p$ circulant fooling-set matrix satisfies $\mathrm{rk}_{\mathbb{Q}}(M) \ge p - 1$ (sharp for odd $p$ via $(1,-1,0,\dots,0)$), and over $\mathbb{C}$ satisfies $\mathrm{rk}_{\mathbb{C}}(M) \ge (p+1)/2$, explaining why composite sizes $n = pq$ are strictly necessary in characteristic zero (unlike Section 3's nonzero-characteristic construction).
- **Explicitly Left Open:** Section 5 Question 1 (`L1095–1097`: smallest constant $C$ in $n \le C(\mathrm{rk}_{\mathbb{k}} M)^2$ in characteristic zero, where $1/2 \le C \le 1$ for general matrices and $1/4 \le C_{\mathrm{circ}} \le 1$ for circulants) and the commented-out `0/1` question (`L1105`) remain open and untouched.

## Gate 1 Novelty Receipt

Checked against local target snapshots (`tools/novelty_grep.py`: 0 matches on `1208.2920` / `Friesen`, 7 unrelated communication-complexity/hypergraph hits on `fooling`), `tools/isitsolved_watch.py` (`counts={}` for `fooling` and `1208.2920`), Crossref (`10.1016/j.ejc.2015.02.016`), Semantic Scholar citations (`10` citers on DOI through 2025/2026 incl. Khoshkhah–Theis `1701.00350`, Pourmoradnasseri–Theis `1608.07038`, Jing 2019 PhD, and Parnas–Shraibman *FCT 2025* / *DAM 2026* `10.1016/j.dam.2026.02.014`), and Google/web search (`2014–2026`). Paywall disclosure: Elsevier *EJC* **48** VoR full text is paywalled, so verification of the primary text rests on `arXiv:1208.2920v3` (`full_paper.tex`) plus post-2015 citing papers (including author Theis's own `arXiv:1608.07038` and Parnas–Shraibman 2025/2026). Full log in [`notes/lit-check.md`](file:///Users/kolinhuang/Documents/open-math/targets/friesen-1208.2920-circulant-fooling-rank/notes/lit-check.md).

## Verification & Audit Receipts

- **Promoted:** Settlement `#164` (`reported=389`), `2026-12-04T17:11:00Z` (`written proof, internally audited`).
- **Direct verification (`exit 0`, `PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1`):**
  - `verify.py` (`251` lines, Suites `0–4` `FRIESEN_1208_2920_CIRCULANT_FOOLING_RANK_PASS`: AST clean, `m=1..15` fooling, exact `Q`-rank `== 4m` for `m=1..8`, `M_m = U_m + V_m` + `Q[x]` GCD `== 4m` for `m=1..10`, Theorem 2 prime-order barrier `p=2,3,5,7,11,13`).
  - `notes/indep_check_check-3.py` (`283` lines, `Suites 0–2` `27+14+49` checks, `INDEP_CHECK_3_FRIESEN_1208_2920_PASS (665 ms)`).
- **Audits:** Gate 1 (`notes/lit-check.md`), prior-art & *EJC* **48** VoR audit (`notes/watch-3-prior-art.md`, `PASS`), Gate 2 novelty (`notes/novelty-gate2-watch-6.md`, `PASS`), check log (`notes/check-check-3.md`, `PASS`), and blind Pro Gate 3 audit (`notes/audit-attack-1.md`, `PASS`, `0` blockers, `0` nits).
