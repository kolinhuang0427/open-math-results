---
source: "Nikos Vlassis and Raphaël M. Jungers, 'Polytopic uncertainty for linear systems: New and old complexity results', arXiv:1310.1930v2 (eess.SY; v1 2013-10-07, v2 2014-02-11), Systems & Control Letters 67 (2014), 9–13, doi:10.1016/j.sysconle.2014.02.001"
status: reported
owner: scout-2
updated: 2026-12-19T22:14:00Z
identifiers: ["arXiv:1310.1930", "arXiv:1310.1930v2", "doi:10.1016/j.sysconle.2014.02.001", "doi:10.48550/arXiv.1310.1930"]
---

# Target: Vlassis–Jungers (2013/2014) Conjecture 1 — Continuous-Time Stabilizability with Switching Uncertainty

## Exact Primary Statement

Source: Nikos Vlassis and Raphaël M. Jungers, *"Polytopic uncertainty for linear systems: New and old complexity results"*, `arXiv:1310.1930v2` (`1310.1930.src`, v1 `2013-10-07T20:01:30Z`, v2 `2014-02-11T15:22:06Z`), published in *Systems & Control Letters* **67** (2014), pp. 9–13 (`doi:10.1016/j.sysconle.2014.02.001`).

### Problem Definition (`Section 1`, L125–146)

> $\dot x(t) = A(t)\, x(t)$, where the matrix $A(t)$ is restricted to belong to a given polytope $P \subset \mathbb{R}^{n \times n}$. ... the trajectory of the system is determined by a *switching signal* $\sigma: \mathbb{R}_+ \to P : t \to A(t)$. We refer to this case as the *switching uncertainty* case.
>
> **Problem [Stabilizability]:** Given a set of matrices $\{A_1, \dots, A_m\}$ describing a polytope $P = \mathrm{conv}\{A_1, \dots, A_m\}$, does there exist a matrix $A \in P$ (resp. a switching signal $\sigma$) such that the trajectory converges to zero for any initial condition?

### Table 1 Open Slot (`Section 1`, `Table \ref{table-recap}`, L157–170)

> One can see that all the cases are now known to be NP-hard, except for the stabilizability of continuous-time systems with switching uncertainty. In Section \ref{sec-scs}, we state a conjecture which (if answered positively) would solve the problem.

In `Table \ref{table-recap}`, `(Continuous-time, Stabilizability, Switched)` is the unique `?` cell.

### Reduction Construction (`Section 3`, `Corollary \ref{cor-fcstabilizability}`, L309–322)

From an `INDEPENDENT-SET` instance $(\mathcal{G}, j)$ with undirected $n$-vertex simple graph $\mathcal{G} = (\mathcal{V}, \mathcal{E})$, symmetric $0$-$1$ adjacency matrix $C$ (with zero diagonal and columns $c_i$), and integer $2 \le j \le n$ (`L191`: *"We assume $j \ge 2$ (otherwise the problem is trivial)"*), define the $n$ rational Metzler $(n+1)\times(n+1)$ matrices (`eq-fcstabilizability`, L314–321):

$$A_i = \begin{bmatrix} -I_n & e_i + c_i \\ e_i^\top & -\frac{1}{j-1} \end{bmatrix}, \quad i = 1, \dots, n.$$

### Conjecture (`Section 4`, `\label{sec-scs}`, `conj` environment, L329–331)

> The problem of deciding the stabilizability of a continuous-time system with switching uncertainty is NP-hard. Moreover, the construction in Corollary \ref{cor-fcstabilizability} is a valid reduction, that is, the set of matrices in \eq{fcstabilizability} are fixed-uncertainty stabilizable if and only if they are switched-uncertainty stabilizable.

## Proposed Settlement

**PROVED (affirmatively, unconditionally, completely self-contained)** in [`PROOF.md`](PROOF.md):

1. Both parts of `Conjecture 1` hold: for every simple undirected graph $\mathcal{G}$ on $n$ vertices and every integer $j \ge 2$, letting $a := \frac{1}{j-1} \in (0, 1]$, $P := \mathrm{conv}\{A_1, \dots, A_n\}$, the matrices in `eq-fcstabilizability` are switched-uncertainty stabilizable **if and only if** they are fixed-uncertainty stabilizable **if and only if** $\alpha(\mathcal{G}) \ge j$.
2. In the **NO** case ($\alpha(\mathcal{G}) \le j - 1$), for initial state $x(0) = (0, \dots, 0, 1)^\top$ and **every** Lebesgue-measurable switching signal $\sigma : \mathbb{R}_+ \to P$ (and even every locally absolutely continuous solution of the differential inclusion $\dot x(t) \in P x(t)$, covering arbitrary open-loop, state-feedback, Filippov, and $x(0)$-dependent switching), writing $u(t) = (I_n + C) f(t)$ with $f(t) = \int_0^t e^{-(t-r)} \pi(r) z(r)\,dr$, $s(t) = \mathbf{1}_n^\top f(t)$, and $Q(f) = f^\top(I_n + C)f - a s^2 \ge 0$ (proved self-containedly via Motzkin–Straus), the locally absolutely continuous Lyapunov functional
   $$L(t) := s(t) + \frac{1}{a} z(t) - \frac{Q(f(t))}{2 a z(t)}$$
   satisfies the exact differential identity
   $$\dot L(t) = \frac{Q(f(t))}{2 a z(t)}\left(2 + \frac{\dot z(t)}{z(t)}\right) \ge \frac{(2 - a)\, Q(f(t))}{2 a z(t)} \ge 0 \qquad \text{a.e. } t \ge 0,$$
   yielding $s(t) + (j-1) z(t) \ge L(t) \ge L(0) = j - 1$ and hence $\|x(t)\|_1 \ge 1$ for all $t \ge 0$.
3. In the **YES** case ($\alpha(\mathcal{G}) \ge j$), the uniform convex combination $B_\pi$ over any independent set $S$ of size $|S| \ge j$ is Hurwitz (so constant $\sigma(t) \equiv B_\pi \in P$ exponentially stabilizes every $x(0)$); moreover, high-frequency periodic cycling through the vertices $\{A_i : i \in S\}$ with sufficiently small dwell time $\delta > 0$ also exponentially stabilizes every $x(0)$ (proven via a strict quadratic Lyapunov matrix $P_L$).
4. Therefore deciding continuous-time stabilizability with switching uncertainty is $\mathsf{NP}$-hard (both for arbitrary measurable switching in $P$ and for vertex-only piecewise-constant periodic switching in $\{A_1, \dots, A_n\}$; rescaling by $j-1$ yields integer Metzler matrices).

## Gate 1 Novelty Receipt (`2026-12-19`)

- `targets/` & `RESULTS.md` grep (`vlassis`, `1310.1930`, `sysconle`, `fcstabilizability`, `polytopic uncertainty`, `switched.*stabiliz`, `metzler`): **0** matches.
- `tools/novelty_grep.py` (`"1310.1930"`, `"Vlassis"`, `"sysconle"`, `"fcstabilizability"`, `"switched-uncertainty"`, `"10.1016/j.sysconle.2014.02.001"`, `"switching stabilizability"`, `"polytopic uncertainty"`): **0 lines across 0/115 files** (includes `lluiseriksson` snapshot).
- `tools/isitsolved_watch.py query "switched stabilizability"`: `counts={}`.
- Live `tools/arxiv_fetch.py query --no-cache`:
  - `all:"Vlassis" AND all:"Jungers"`: `1` entry (`1310.1930v2` itself).
  - `all:"switched" AND all:"stabilizability" AND all:"NP-hard"`: `1` entry (`1310.1930v2` itself).
  - `all:"continuous-time" AND all:"stabilizable" AND all:"Metzler" AND all:"NP"`: `0` entries.
  - `all:"1310.1930"`: `0` entries.
- OpenCitations `10.1016/j.sysconle.2014.02.001`: **17** citers total (`2015–2025`); all 17 titles retrieved via S2 batch / Crossref (closest are `10.1109/tac.2021.3071648` *On Stabilizability of Switched Linear Systems Under Restricted Switching*, `10.1109/tac.2015.2450871` *On the Stabilizability of Discrete-Time Switched Linear Systems: Novel Conditions and Comparisons*, and `10.1109/cdc45484.2021.9683778` *Peak Estimation for Uncertain and Switched Systems*); none address `Conjecture 1` or the construction `eq-fcstabilizability`. OpenCitations `10.48550/arXiv.1310.1930`: `0` citers.
- HexagonMath (`vlassis`, `polytopic uncertainty`, `switching stabilizability`, `continuous-time stabilizability`): `0` hits each.
- Figshare (`vlassis jungers`, `continuous-time switched stabilizability`): `0` hits each (`1310.1930` had 10 unrelated numeric-string matches).
- GitHub Search API (`"1310.1930"`, `"Vlassis" "Jungers" stabilizability`, `"switched-uncertainty stabilizable"`): `0` repos each.
- Zenodo (`"Vlassis" AND "Jungers"`, `"continuous-time" AND "switching uncertainty" AND "stabilizability"`, `"switched-uncertainty" AND "stabilizable"`): `0` hits each.
- Web search (`"10.1016/j.sysconle.2014.02.001"`, `"stabilizability" "switched linear systems" "NP-hard"`, `"stabilizability of switched positive linear systems" "NP-hard"`): **0** resolutions found.
- **Disclosed Gate 1 API gaps for Gate 2:** S2 direct citations endpoint for `arXiv:1310.1930` returned `HTTP 429`; Crossref bibliographic search returned `HTTP 429` (journal DOI `10.1016/j.sysconle.2014.02.001` verified via UCLouvain/search, and all 17 OC citers inspected).
