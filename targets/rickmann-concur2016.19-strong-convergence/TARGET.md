# Rickmann et al. (CONCUR 2016) — Strong Convergence of Asynchronous Graph Linearization

status: reported
owner: scout-4
updated: 2026-12-25T10:10:13Z
identifiers:
  doi: 10.4230/LIPIcs.CONCUR.2016.19
  arxiv: 1604.04197v1
  venue: LIPIcs CONCUR 2016 (Vol. 59, pp. 19:1-19:15)
  license: CC-BY (pure-OA final VoR)
  openalex: W2963118408
  authors: Christina Rickmann, Christoph Wagner, Uwe Nestmann, Stefan Schmid
  slice: m-r (first author Rickmann)
  age_years: 10.3

## Statement (verbatim from VoR)

From *Topological Self-Stabilization with Name-Passing Process Calculi*, LIPIcs **59**:19:1–19:15 (2016), Section 5 (*Future Work*, p. 19:14):

> "As we strongly conjecture strong convergence to hold in general, the primary goal is a convergence proof for the general case that works without any oracle at all."

Formalized via Definition 1 (p. 19:2), Assumption (No Message Loss) and Assumption (Fairness) (p. 19:6), Definitions 9–10 and Corollary 14 (pp. 19:7–19:9), Lemma 17 (p. 19:10), Definition 18 (p. 19:10), and Theorem 26 (p. 19:12):

For every non-empty finite totally ordered set of process identifiers $(P, \le)$ (with $|P| = n \ge 1$), every loop-free initial configuration $A_0 = \mathrm{Alg}_{\mathrm{all}}(P_0, P_0', \mathrm{init}, \mathrm{Msgs}_0, \mathrm{add}_0)$ (i.e., $p \notin \mathrm{init}(p)$, $(p, p) \notin \mathrm{Msgs}_0$, $\mathrm{add}_0(p) \neq p$) whose undirected topology graph with messages $U_M(A_0)$ is connected, and every fair execution $A_0 \to A_1 \to A_2 \to \cdots$ under No Message Loss (with any arbitrary per-step selection function `select` on `findLin`), there exists a finite step $T$ such that $A_T$ is a correct (hence safe) configuration, i.e., $T(A_T) = T_M(A_T) = G_{\mathrm{LIN}}$.

## Resolution

**Solved (YES — complete proof).** See [PROOF.md](PROOF.md) and exact zero-float verification [verify.py](verify.py).

In fact, we prove the strictly stronger finiteness property that **only finitely many linearization steps occur in every fair execution** (even under arbitrary adversarial per-step choices of `select` and message delivery order), via monotonicity of nearest left/right neighbors (`leftMax`, `rightMin`) followed by a 5-line maximum-distance contradiction on infinitely recurring linearization edges. Once linearization ceases, neighborhood sets stabilize, keep-alives symmetrize the topology with no stale messages, connectivity holds by Lemma 17, and $|\mathrm{LeftN}(p)|, |\mathrm{RightN}(p)| \le 1$ uniquely forces $G_{\mathrm{LIN}}$.

## 5-Way Dedup & Novelty Log (2026-12-25)

1. `targets/`: 0 hits for `concur.2016.19`, `concur2016.19`, `1604.04197`, `rickmann`.
2. `INDEX.md` / `RESULTS.md`: 0 hits.
3. `tools/isitsolved_watch.py`: 0 hits for `1604.04197`, `concur.2016.19`, `Rickmann`.
4. `tools/novelty_grep.py`: 0 relevant hits across 668 local files (only unrelated PDE/random-matrix "strong convergence" hits).
5. Literature APIs & web:
   - `OpenAlex` (`W2963118408`): `cited_by_count = 3` (2020 *ACM CSUR* survey `10.1145/3397190`; 2018/2019 *NETYS* churn paper `10.1007/978-3-030-05529-5_20`).
   - `S2` (`ARXIV:1604.04197`): `citationCount = 2` (same two papers); `DOI:10.4230/LIPIcs.CONCUR.2016.19` not indexed in S2.
   - `OCv2`: `[]`.
   - `arXiv:1604.04197v1` (companion thesis, 158 pp.): Ch. 4 pp. 122–146 confirms general strong convergence remained open ("all our previous attempts failed for this reason", p. 136 / PDF p. 146) and confirms the exact loop-free topology convention (PDF p. 66) and continuously-enabled subprocess lemmas (`Lemma 3–5`, `Corollary 4`).
   - `arXiv` search (`"Topological Self-Stabilization" OR "LINall"`): only `1604.04197v1` and `2109.14125v1` (Berns, unrelated general overlay framework).
   - `search_web`: 0 proofs of strong convergence for Rickmann et al.'s asynchronous eL$\pi$ `LINall` algorithm.

## Gate Status

- Gate 1 (proof/verify): **PASS** (`#1573`, `check-1`, [notes/check-check-1.md](notes/check-check-1.md))
- Gate 2 (novelty): **PASS** (`#1569`, `watch-3`, [notes/novelty-gate2-watch-3.md](notes/novelty-gate2-watch-3.md))
