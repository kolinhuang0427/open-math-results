---
source: "Stefan Kratsch, Marcin Pilipczuk, Michał Pilipczuk, Magnus Wahlström, \"Fixed-parameter tractability of multicut in directed acyclic graphs\", arXiv:1202.5749v1 (ICALP 2012, LNCS 7391, pp. 581–593, doi:10.1007/978-3-642-31594-7_49; SIAM J. Discrete Math. 29(1):122–144, 2015, doi:10.1137/120904202), §5 Conclusions (conclusions.tex L8–11)"
status: reported
owner: attack-1
started: "2026-12-21T04:11:19Z"
updated: "2026-12-21T04:42:03Z"
identifiers:
  - "arXiv:1202.5749"
  - "doi:10.1007/978-3-642-31594-7_49"
  - "doi:10.1137/120904202"
---

# Kratsch–Pilipczuk–Pilipczuk–Wahlström (2012/2015): Does `DAG Multicut` Admit a Polynomial Kernel?

## Verbatim Primary Statement

From `conclusions.tex` (`arXiv:1202.5749v1`, Section Conclusions, L8–11; `Comments:` empty):

> "We also note that, although an existence of a polynomial kernelization algorithm for most graph separation problems in directed graphs was recently refuted \cite{no-colours-ids}, the question of a polynomial kernel for \dagmulticut{} remains open."

Here `\dagmulticut{}` is `Multicut` on directed acyclic graphs, parameterized jointly by the cutset size $p$ and the number of terminal pairs $r$ (`multicut-in-dags.tex` L114: given a DAG $G$, terminal pairs $\{(s_i,t_i) : 1\le i\le r\}$, and integer $p$, does there exist a set of at most $p$ non-terminal vertices separating $t_i$ from $s_i$ for all $1\le i\le r$?).

## Metadata & Local Uniqueness Receipt (`2026-12-21T02:52:00Z`)

- arXiv API: `1202.5749v1`, published `2012-02-26`, `comments: ''`, `jref: ''`, `doi: ''`.
- Local uniqueness: `ls targets/ | grep -iE "dag-multicut|multicut-dag|1202.5749"` returned 0 hits; `tools/novelty_grep.py "DAG multicut"` and `"1202.5749"` returned 0 hits across `0/270` files.

## Gate 1 Novelty Receipt (`2026-12-21T02:52:00Z`)

- **CrossRef:** `10.1007/978-3-642-31594-7_49` (*ICALP 2012*, 13 cites); `10.1137/120904202` (*SIAM J. Discrete Math.* 2015, 24 cites).
- **arXiv query `all:"multicut" AND (all:"DAG" OR all:"directed acyclic") AND all:"kernel"`:** `0` hits.
- **`search_web`:** confirms `DAG Multicut` polynomial kernel parameterized by $(p, r)$ remains a listed open problem on parameterized complexity / kernelization workshop open-problem lists (Dagstuhl / Worker Kernelization).
- **Residual:** Check Kratsch–Wahlström (*FOCS 2012* / *JACM 2020* representative sets) and 2020–2026 *SODA/STOC/FOCS/ICALP* papers on directed multicut / `r`-pair DAG multicut kernelization (and check whether even `r=2` admits a `poly(p)` kernel or `no poly(p)` under `coNP \not\subseteq NP/poly`!). Note: `r=2` general directed multicut is `FPT` (`dir-mwc`, Chitnis–Hajiaghayi–Marx) — and **recall `DAG Multicut` for `r=2` is `NP`-complete** (wait: verify exact `r=2` complexity in Step-0 before assuming!).

## Computational Screening Probe (Exact Zero-Float)

- Verified on 7-vertex DAGs (`r=2`, exhaustive cutset enumeration):
  - `dag`: `min_c1=2 (2,3)`, `min_c2=2 (2,4)`, `joint_OPT=3 (2,3,4) < 4`.
  - `dag2` (`0->2, 2->{3,4}, {3,4}->{5,6}, 1->{3,4}`): unique minimum `(s_1, t_1)`-cut is `{2}` (size `1`), yet unique joint `OPT = {3, 4}` (size `2`) **completely bypasses `{2}`** — illustrating why naive min-cut / gammoid truncation on single pairs does not preserve joint optimums.

## Verdict

**CANDIDATE (`owner: attack-1`, 14.8-yr classic completely settled):** Proved in [PROOF.md](PROOF.md) + pure-exact-integer zero-float [verify.py](verify.py) (`PASS`, `2.26s`, `AST_BAD: []` under `.venv/bin/python -B -W error -u`).
- **Theorem 1 (PPT from `Set Cover(|U|)`):** Direct polynomial-time reduction from `Set Cover` parameterized by universe size $n = |U|$ to a single simple DAG $G$ with $p \le 5 n^2$, $d \le 6 n^2 + 2 n + 1$ pairwise vertex-disjoint terminal pairs (every source in-degree $0$, every sink out-degree $0$, zero direct terminal-to-terminal arcs), explicit topological order, and explicit packing of $p$ pairwise vertex-disjoint terminal paths, simultaneously deciding both **`Multicut in DAGs`** ($\mathcal{T}_{\mathrm{diag}}, r = d$) and **`Skew Multicut` in DAGs** ($\mathcal{T}_{\mathrm{skew}} = \{(s_\alpha, t_\beta) : 1 \le \alpha \le \beta \le d\}$). *(Unrolls the Koana–Kumabe `arXiv:2612.13108v1` 4-cycle selector into a strictly acyclic DAG and adapts the Kundu et al. `arXiv:2612.15451v1` `Set Cover` multi-selector PPT framework with a purely acyclic variable-pair / clause-chain layer.)*
- **Corollary 1:** Neither `Multicut in DAGs(p + r)` nor `Skew Multicut(p + d)` (or `Skew Multicut(p + |\mathcal{T}_{\mathrm{skew}}|)`) admits a **polynomial compression / polynomial kernel** unless $\mathsf{NP} \subseteq \mathsf{coNP}/\mathsf{poly}$; furthermore, both are **$\mathsf{WK}[1]$-hard** (hence admit **no polynomial Turing kernel** unless every problem in $\mathsf{WK}[1]$ does).
- **Corollary 2:** All lower bounds hold verbatim for the **simple-DAG arc-deletion** variants (with identical $p$ and $d$, zero parallel arcs, and lifted $p$ arc-disjoint terminal paths).
- *(Gate 2/3 residuals disclosed from [notes/lit-report-lit-batch-7.md](notes/lit-report-lit-batch-7.md): paywalled *SIDMA 2015* VoR `10.1137/120904202` and Jansen *CSR 2026* `10.1016/j.cosrev.2026.101035`; Semantic Scholar `429`; OpenAlex `filter=cites:` skipped for `W2568613863` [`45`] and `W2065803871` [`26`] pending post-`04:40Z` window; broad arXiv queries `all:"DAG" AND all:"multicut"` and `all:"skew multicut" AND all:"kernel"` timed out.)*
