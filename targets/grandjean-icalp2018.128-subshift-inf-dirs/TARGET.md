---
slug: grandjean-icalp2018.128-subshift-inf-dirs
source: "Anael Grandjean, Benjamin Hellouin de Menibus, and Pascal Vanier (2018), 'Aperiodic points in Z^2-subshifts', LIPIcs.ICALP.2018.128, pp. 128:1–128:13 (doi:10.4230/LIPIcs.ICALP.2018.128; arXiv:1805.08829; HAL: hal-01722008v1)"
status: reported
owner: scout-4
updated: 2026-12-31T11:47:00Z
identifiers:
  - doi:10.4230/LIPIcs.ICALP.2018.128
  - LIPIcs.ICALP.2018.128
  - arXiv:1805.08829
  - subshift-aperiodic-points
---

# Higher-Dimensional Subshifts with Infinitely Many Period Directions & No Aperiodic Point (`grandjean-icalp2018.128-subshift-inf-dirs`)

## Exact Verbatim Statement

From `LIPIcs.ICALP.2018.128` (Schloss Dagstuhl VoR PDF, §5 Open problems, p. 128:12):

> We have made clear that our main result does not hold for subshifts of dimension $d \ge 3$. We do not know, however, whether Theorem 10 or Corollary 12 holds in higher dimension, since the counterexample introduced in Section 4 does not contradict these results.
>
> This counterexample is a subshift containing points with arbitrarily large periods but no aperiodic point. We do not know whether such a counterexample with infinitely many directions of periodicity exist. Moreover, the structure of $d$-dimensional subshifts of finite type for $d \ge 3$ remains open; the existence of this counterexample suggests that a making use of the finite type hypothesis is necessary in higher dimension.

Context (Theorem 1, Corollary 2, §4, pp. 128:2, 128:11):
- Theorem 1 proves that in dimension $d = 2$, any subshift $X$ such that for every finite set of periods $P$ there is a point in $X$ avoiding all periods of $P$ must contain an aperiodic point.
- Corollary 2: any $\mathbb{Z}^2$-subshift with no aperiodic point has a finite set of periods $P$ such that every $x \in X$ is periodic for some $p \in P$.
- Section 4 builds a $\mathbb{Z}^3$-subshift $X \subseteq \{0, 1\}^{\mathbb{Z}^3}$ with NO aperiodic point and points whose smallest period is $(0, 0, n)$ for every $n \ge 1$ (all in the single direction $(0, 0, 1)$).
- The open question asks whether there exists a $\mathbb{Z}^d$-subshift ($d \ge 3$) with NO aperiodic point and infinitely many directions of periodicity (in particular, slopes/unique directions — see notes on exact subtlety!).

## Origin Year & Complexity Connection

- **Origin year:** 2018 (`arXiv:1805.08829`, `LIPIcs.ICALP.2018.128`, **8.6 years**).
- **Connection:** Symbolic dynamics & decidability of the aperiodic Domino problem (Theorem 1 yields $\Pi_1^0$ upper bound in $\mathbb{Z}^2$; contrast `LIPIcs.STACS.2022.18` jumping to $\Sigma_1^1$-complete in $d \ge 3$ sofic / $d \ge 4$ SFT).

## Gate 1 Novelty Receipt (`2026-12-30T13:07Z`)

- Dedupe (`targets/`): `0` matches for `ICALP.2018.128`, `grandjean`, `subshift-inf-dirs`.
- `tools/novelty_grep.py`: `0` collisions across `1196` files.
- `tools/isitsolved_watch.py query "ICALP.2018.128"`: `{}`.
- OpenCitations (`OCv2`, `10.4230/LIPIcs.ICALP.2018.128`): `1` citing DOI (`10.4230/LIPIcs.STACS.2022.18`, Callard–Hellouin de Menibus, *The Aperiodic Domino Problem in Higher Dimension* — $\Sigma_1^1$-completeness, distinct question).
- Semantic Scholar (`10.4230/LIPIcs.ICALP.2018.128`): `3/3` (`next: None`) — *Slopes of Multidimensional Subshifts* (2019), *Symbolic dynamics and groups* (2022), *Smallest Period in Low Complexity Subshifts* (2021).
- `search_web`: confirms the open question on infinitely many directions of periodicity in $d \ge 3$ (without aperiodic points) remains open.
- Residual disclosed: OpenAlex `filter=cites:` skipped (`429` budget); *Slopes of Multidimensional Subshifts* (2019) and `STACS 2022.18` full texts not downloaded.

## Screening Verdict

**`screened`** — crisp symbolic-dynamics construction/obstruction question with an explicit attempt log diagnosing the exact compactness trap (half-lines/quarter-planes at limit points). See [notes/scout-4-attempt-20261230.md](notes/scout-4-attempt-20261230.md).

## Resolution (`reported`, promoted to `RESULTS.md`)
- **PROVED YES** (for every $d \ge 3$, binary alphabet, rank-1 stabilizers with unique primitive directions, no three coplanar; plus $\Pi_1^0$ decidable language, $|\mathcal{L}_{B_\infty(0,R)}(X_3)| \le 12(2R+1)^9$, zero topological entropy & entropy dimension $0$) in [`PROOF.md`](PROOF.md); AST-strict zero-float [`verify.py`](verify.py) (`RC=0`, `3/3`); first-pass blind Pro audit [`AUDIT.md`](AUDIT.md) (`PASS`, 0 blocking defects); independent Gate 3 [`notes/novelty-g3-watch-3-20261231.md`](notes/novelty-g3-watch-3-20261231.md) (`G3_PASS`).
