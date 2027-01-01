---
status: reported
owner: scout-2
updated: "2027-01-01T21:40:52Z"
source: "Eric Angel, Evripidis Bampis, and Vincent Chau, Throughput Maximization in the Speed-Scaling Setting, STACS 2014, LIPIcs 25:53-62 (arXiv:1309.1732v1)"
identifiers:
  - doi:10.4230/LIPIcs.STACS.2014.53
  - arXiv:1309.1732v1
  - LIPIcs:25:53-62
doi: 10.4230/LIPIcs.STACS.2014.53
vor_url: https://drops.dagstuhl.de/storage/00lipics/lipics-vol025-stacs2014/LIPIcs.STACS.2014.53/LIPIcs.STACS.2014.53.pdf
vor_pdf_sha256: c9af238a1fcfc388bf4f7f4a81d4cbf65ac05a5d003ea1fa11b6fbf61c088981
license: CC-BY 3.0
---

# Angel–Bampis–Chau (STACS 2014) — Complexity of Offline Preemptive Speed-Scaling Throughput Maximization ($1 \mid pmtn, r_j, E \mid \sum U_j$)

## Source & License

- **Paper:** Eric Angel, Evripidis Bampis, and Vincent Chau, *Throughput Maximization in the Speed-Scaling Setting*, in *31st Symposium on Theoretical Aspects of Computer Science (STACS 2014)*, LIPIcs **25**, pp. 53–62, Schloss Dagstuhl – Leibniz-Zentrum für Informatik, 2014 (available `2014-03-05`, **12.8 yrs** old).
- **Preprint:** `arXiv:1309.1732v1` (submitted `2013-09-06`; source file `equal_length.tex`).
- **VoR PDF:** `686,037` bytes, SHA-256 `c9af238a1fcfc388bf4f7f4a81d4cbf65ac05a5d003ea1fa11b6fbf61c088981`.
- **License:** Creative Commons Attribution 3.0 Unported (`CC-BY 3.0`; verified on VoR p. 1 and DataCite `rightsList: ['cc by 3.0']`).

## Verbatim Open Problem (VoR Abstract p. 53 & §4 Conclusion p. 61; `1309.1732` `equal_length.tex` L1011)

VoR p. 61 (PDF p. 9), §4 *Conclusion*:

> In this paper, we proved that there is a pseudo-polynomial time algorithm for solving the problem optimally. This result is a first (partial) answer to the complexity status of the throughput maximization problem in the offline setting. Our result shows that the problem is not strongly NP-hard, but the question of whether there is a polynomial time algorithm for it remains a challenging open question.

VoR p. 53 (PDF p. 1), Abstract:

> While the preemptive energy minimization problem has been solved in polynomial time [Yao et al., FOCS’95], the complexity of the problem of maximizing the throughput remained open until now. We answer partially this question by providing a dynamic programming algorithm that solves the problem in pseudo-polynomial time. While our result shows that the problem is not strongly NP-hard, the question of whether the problem can be solved in polynomial time remains a challenging open question.

Relevant model definition (VoR p. 54, PDF p. 2, §1): $n$ jobs $J_j = (p_j, r_j, d_j)$ with integer work $p_j$, release date $r_j$, deadline $d_j$; single speed-scalable processor with power $P(t) = s(t)^\alpha$ ($\alpha > 1$ constant); energy budget $E$; preemption allowed. Problem denoted $1 \mid pmtn, r_j, E \mid \sum U_j$ (unweighted; maximize number of jobs completed in $[r_j, d_j)$ using energy $\le E$). Note: the weighted version $1 \mid pmtn, r_j, E \mid \sum w_j U_j$ is already $\mathsf{NP}$-hard even with common $r_j, d_j$ (Angel et al., TAMC 2013), whereas the unweighted version has arbitrary $p_j$ and is solved in $O(n^6 L^9 P^9)$ pseudo-polynomial time by Theorem 14 (VoR p. 61; $L = \max_j (d_j - r_j)$? Note `equal_length.tex` gives the exact parameter definitions).

## Prior-Work & Novelty Receipt (`2027-01-01T09:48:50Z`, `0` OpenAlex credits)

- **Local dedup:** No prior entries or matching records found for `1309.1732` or `STACS.2014.53` across prior screened records, index/results logs, or external watchlists (distinct from unrelated online competitive-ratio and later papers by overlapping authors).
- **Citation/status checks (`0` OA credits):**
  - DataCite (`api.datacite.org/dois/10.4230/LIPIcs.STACS.2014.53`): `pub=2014-03-05`, `cit=0`, `rights=['cc by 3.0']`.
  - CrossRef: `HTTP 404` (expected for DataCite-registered LIPIcs DOI).
  - OpenCitations v2: `oc_n=1`, `max_yr=['2014']`.
  - `arXiv:1309.1732`: still `v1` (`2013-09-06`).
  - Web search (`2015..2026` followups on `Angel Bampis Chau` / `1|pmtn,rj,E|sum Uj`): surfaced Angel–Bampis–Chau–Letsios agreeable-deadlines paper and multiprocessor extensions; did NOT surface an $\mathsf{NP}$-hardness proof or polynomial-time algorithm for unweighted $1 \mid pmtn, r_j, E \mid \sum U_j$.
- **Follow-up checks:** Check `arXiv:1309.1732` / journal versions (e.g., *J. Scheduling* / *Algorithmica* / Bampis–Chau / Antoniadis et al. / Kulkarni–Pruhs / Im–Li) and exact definition of `L, P` in Theorem 14 (binary-encoded $r_j, d_j, p_j, E$) plus real-algebraic precision of $s(t)^\alpha$.

## Initial Tractability / Small-Case Note

- **Sharp binary question:** Is unweighted $1 \mid pmtn, r_j, E \mid \sum U_j$ (for fixed rational $\alpha > 1$, e.g. $\alpha = 2$ or $\alpha = 3$) in $\mathsf{P}$ or weakly $\mathsf{NP}$-hard?
- **Why promising:** Because Theorem 14 rules out strong $\mathsf{NP}$-hardness, any hardness proof must reduce from a **weakly** $\mathsf{NP}$-hard problem such as `Partition` or `Subset Sum` using binary-encoded $p_j$ (note: for unweighted $p_j = p$, `1|pmtn, r_j, p_j=p, E|\sum U_j` is actually solvable in polynomial time, whereas *arbitrary* integer $p_j$ lets you encode `Subset Sum` item sizes directly as $p_j$!).
- **Immediate test attack (common $r_j = 0, d_j = D$?):** If all jobs share $[0, D]$, selecting $k$ jobs of minimum total work $\sum_{j \in S} p_j$ minimizes energy $(\sum p_j)^\alpha / D^{\alpha-1}$, which is trivially greedy (pick $k$ smallest $p_j$)! Thus any `Partition`/`Subset Sum` reduction **must** use staggered release dates/deadlines $[r_j, d_j)$ so that the convex energy function $x^\alpha / t^{\alpha-1}$ forces balancing work across disjoint/nested intervals — e.g., a pair of intervals where placing item $j$ (work $p_j$) in slot A vs. slot B keeps total throughput fixed while attaining energy $\le E$ iff $\sum_{j \in A} p_j = \sum_{j \in B} p_j$ (by strict convexity of $x^\alpha$!). That is remarkably close to the Bansal–Dürr–Thang–Vásquez `Partition` energy-convexity gadget pattern.
- **Exact caveat:** Check the exact input encoding in Theorem 14 (if $L$ is only $\max(d_j - r_j)$ and $P = \sum p_j$, a reduction with binary-encoded $r_j, d_j, p_j$ makes $O(n^6 L^9 P^9)$ pseudo-polynomial). Also note that unweighted `1|r_j, pmtn|\sum U_j` (no energy) is $O(n^4)$ (Lawler 1990), and with energy and agreeable deadlines is $\mathsf{P}$ (Angel et al. TAMC 2013), so staggered non-agreeable intervals $[r_j, d_j)$ are essential.

## Verdict

**`REPORTED`** (`2027-01-01`: blind Pro Pass-2 `audit-5` `PASS` [AUDIT.md](AUDIT.md), 0 blockers / 0 nits; fresh independent Gate 3 `watch-3` `G3_PASS` [notes/novelty-g3-watch-3-20270101.md](notes/novelty-g3-watch-3-20270101.md), `2027-01-01T21:39:55Z`; `verify.py` SHA-256 `0327df9e3aa7211714b2ec3aada72dcd597cdc6fa7366271d16962244e0fc557`, `4909` AST nodes, `556` lines, `RC=0`) — Resolved in [PROOF.md](PROOF.md) (weakly $\mathsf{NP}$-hard for every fixed rational constant $\alpha = u/v > 1$; weakly $\mathsf{NP}$-complete for every fixed integer $\alpha \ge 2$, via polynomial-time reduction from Equal-Cardinality Partition); companion verifier at [verify.py](verify.py) (SHA-256 prefix `0327df9e`, `4909` AST nodes, `RC=0`).
