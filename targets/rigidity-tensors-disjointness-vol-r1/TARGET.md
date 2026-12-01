---
source: https://github.com/kolinhuang0427/open-conjectures/blob/63ab8e4b32124d356c09c4c80e429758b8965359/conjectures/rigidity-tensors-disjointness-vol-r1/CONJECTURE.md
status: reported
owner: attack-5
created: 2026-12-01T07:27:06Z
updated: 2026-12-01T09:34:00Z
identifiers:
  - rigidity-tensors-disjointness-vol-r1
  - Schatten-6/5 Volume Lower Bound for Depth-2 Real Linear Circuits of Boolean Matrices
  - arXiv:2509.14489v1
  - arXiv:2603.15565v2
  - arXiv:2102.11992v1
  - ECCC TR24-142
  - Alman
  - Baitian Li
  - Lixi Ye
  - depth-2 linear circuit
  - 1/2-volume complexity
  - Schatten-6/5
  - disjointness matrix
---

# Conjecture: Schatten-$6/5$ Volume Lower Bound for Depth-2 Real Linear Circuits of Boolean Matrices (`rigidity-tensors-disjointness-vol-r1`)

## Primary Source & Verbatim Statement

- **Source:** `kolinhuang0427/open-conjectures`, [`conjectures/rigidity-tensors-disjointness-vol-r1/CONJECTURE.md`](https://github.com/kolinhuang0427/open-conjectures/blob/63ab8e4b32124d356c09c4c80e429758b8965359/conjectures/rigidity-tensors-disjointness-vol-r1/CONJECTURE.md) (commit `63ab8e4b32124d356c09c4c80e429758b8965359`, `status: promoted`, `updated: 2026-11-29T22:22:54Z`).

### Verbatim Formal Definitions and Conjecture

> ## Formal Definitions
>
> Let $N \ge 1$ be an integer. All matrices below have entries in $\mathbb{R}$.
>
> 1. **Depth-2 Synchronous Real Linear Circuit and Wire Size:**
>    Following Alman–Li ([`arXiv:2509.14489v1`](https://arxiv.org/abs/2509.14489), Sec. 3.2) and Ye ([`arXiv:2603.15565v2`](https://arxiv.org/abs/2603.15565), Sec. 1.1.1), a *depth-2 synchronous linear circuit* over $\mathbb{R}$ computing $M \in \mathbb{R}^{N \times N}$ is a pair $C = (A, B)$ with $A \in \mathbb{R}^{N \times w}$ and $B \in \mathbb{R}^{w \times N}$ ($w \in \mathbb{Z}_{\ge 0}$) satisfying
>    $$M \;=\; A B \;=\; \sum_{k=1}^w A[*, k]\, B[k, *]$$
>    (where $A[*, k] \in \mathbb{R}^N$ is the $k$-th column of $A$, $B[k, *] \in \mathbb{R}^{1 \times N}$ is the $k$-th row of $B$, and the empty sum $w = 0$ computes $0_{N \times N}$). Its *wire size* is $\mathrm{S}(C) := \operatorname{nnz}(A) + \operatorname{nnz}(B)$, where $\operatorname{nnz}(\cdot)$ denotes the number of nonzero real entries, and $\mathrm{S}_{\mathbb{R}}(M) := \min_{AB = M} \mathrm{S}(C)$.
>
> 2. **Balanced ($1/2$)-Volume ($\mathrm{S}_{\mathbb{R}, 1/2}(M)$):**
>    For a depth-2 circuit $C = (A, B)$ with $w$ intermediate nodes, its *$(1/2)$-volume* ([`arXiv:2509.14489v1`](https://arxiv.org/abs/2509.14489), Sec. 4.1, $\alpha = 1/2$) is
>    $$\rho_C(1/2) \;:=\; \sum_{k=1}^w \sqrt{\operatorname{nnz}(A[*, k]) \cdot \operatorname{nnz}(B[k, *])}.$$
>    The *real $(1/2)$-volume complexity* of $M \in \mathbb{R}^{N \times N}$ is
>    $$\mathrm{S}_{\mathbb{R}, 1/2}(M) \;:=\; \inf\!\left\{ \rho_{(A, B)}(1/2) \;:\; w \in \mathbb{Z}_{\ge 0},\; A \in \mathbb{R}^{N \times w},\; B \in \mathbb{R}^{w \times N},\; A B = M \right\}.$$
>    By AM–GM applied termwise, $\mathrm{S}_{\mathbb{R}, 1/2}(M) \le \frac{1}{2} \mathrm{S}_{\mathbb{R}}(M)$, and for every $M \in \mathbb{R}^{N \times N}$ with real spiky rank $\operatorname{spiky}^{\mathbb{R}}(M)$ (or equality/blocky rank $\mathrm{Q}_{\mathbb{R}}(M) = \operatorname{br}^{\mathbb{R}}(M)$), $\mathrm{S}_{\mathbb{R}, 1/2}(M) \le N \cdot \operatorname{spiky}^{\mathbb{R}}(M) \le N \cdot \mathrm{Q}_{\mathbb{R}}(M)$.
>
> 3. **Schatten-$p$ Norm ($\|M\|_{S_p}$):**
>    For any real $p \ge 1$ and any $M \in \mathbb{R}^{N \times N}$ with singular values $\sigma_1(M) \ge \dots \ge \sigma_N(M) \ge 0$ (the nonnegative square roots of the eigenvalues of $M^T M$), the *Schatten-$p$ norm* of $M$ is
>    $$\|M\|_{S_p} \;:=\; \left(\sum_{i=1}^N \sigma_i(M)^p\right)^{1/p}.$$
>    In particular, $\|M\|_{S_1} = \|M\|_*$ (nuclear norm), $\|M\|_{S_2} = \|M\|_F$ (Frobenius norm), and for $p = 6/5$, $\|M\|_{S_{6/5}} = \bigl(\sum_{i=1}^N \sigma_i(M)^{6/5}\bigr)^{5/6}$.
>
> ## Main Conjecture Statement
>
> > **Conjecture (`rigidity-tensors-disjointness-vol-r1`)**
> >
> > For every positive integer $N \ge 1$ and every Boolean matrix $M \in \{0, 1\}^{N \times N}$,
> > $$\mathrm{S}_{\mathbb{R}, 1/2}(M) \;\ge\; \|M\|_{S_{6/5}}.$$

## Gate 1 Novelty Receipt

Checked UTC `2026-12-01T07:27:15Z` – `2026-12-01T07:29:15Z`:
- `tools/novelty_grep.py` across `watch/snapshots/**` (`1219` files):
  - Queries: `"rigidity-tensors-disjointness-vol-r1"`, `"2509.14489"`, `"2603.15565"`, `"2102.11992"`, `"1/2-volume"`, `"spiky"`, `"Alman-Li"`, `"volume complexity"` (and initial run with `"Schatten"`, `"disjointness"`).
  - Hits: Only `watch/snapshots/open-conjectures/` (source repository), `watch/snapshots/arxiv/tracked_versions.json` (`2509.14489v1`), `watch/snapshots/arxiv/eccc_*` (`TR26-030` spiky rank), and `watch/snapshots/discovered/MacchaCat__depth2-threshold-barriers.json` (which cites `2509.14489` for threshold-circuit barriers and explicitly claims no new circuit lower bounds). No proof or disproof of the Schatten-$6/5$ $(1/2)$-volume bound.
- `tools/isitsolved_watch.py query`:
  - Queries: `2509.14489`, `2603.15565`, `2102.11992`, `Schatten-6/5`, `rigidity-tensors-disjointness-vol-r1`.
  - Result: Exit code 0; `counts={}` on all five queries.
- `gh api` issue search:
  - `search/issues?q=repo:1337isnot1337/solved-conjectures+rigidity-tensors-disjointness-vol-r1`: `0`.
  - `search/issues?q=repo:kolinhuang0427/open-conjectures+rigidity-tensors-disjointness-vol-r1`: `0`.
  - Note: `search/code` returned HTTP 403 (API rate limit exceeded).
- `tools/arxiv_fetch.py` & web search (`search_web` on `"1/2-volume" "linear circuit" OR "S_{R, 1/2}" OR "spiky rank" "2509.14489"`, `"2603.15565" "linear circuit" OR "disjointness" OR "volume"`, `"Alman" "Li" "volume" "Schatten" "linear circuit"`, `site:eccc.weizmann.ac.il "linear circuit" "volume" OR "Alman" "Li"`):
  - Confirmed `2509.14489v1` (Alman–Li, FOCS 2025) introduces $\alpha$-volume and proves $O(N^{1.2495})$ depth-2 circuit for $R_n$, `2603.15565v2` (Lixi Ye, Sept 2026) improves $R_n$ to $O(N^{1.2449})$ ($\sigma_{\mathbb{F}}(R_1) < 2^{1.244844}$), and `2610.10446v2` (Baitian Li–Lixi Ye, Nov 2026) designs depth-2 linear circuits for partial match. No paper or preprint proving or disproving $\mathrm{S}_{\mathbb{R}, 1/2}(M) \ge \|M\|_{S_{6/5}}$ for all Boolean $M$ was found.
- **What was not covered:** GitHub global code search (`search/code` hit rate limit 403) and private/non-indexed preprints.

## Verdict & Audit Trail (DISPROVED — `reported`)

- **Resolution:** **DISPROVED** in [`COUNTEREXAMPLE.md`](COUNTEREXAMPLE.md) (exact-arithmetic script [`verify.py`](verify.py) prints `PASS`) via the symmetric Boolean Cayley matrix $M_{11}[X, Y] = \mathbf{1}[\det_{\mathbb{F}_2}(X + Y) \neq 0]$ ($N = 2^{121}$), with explicit depth-2 circuit $\mathrm{S}_{\mathbb{R}, 1/2}(M_{11}) \le r(11, 2)\cdot 2^{121}$ and exact real Walsh–Hadamard full-rank singular-value lower bound $\|M_{11}\|_{S_{6/5}}^6 \ge |\mathrm{GL}_{11}(\mathbb{F}_2)|^5 \cdot 2^{330} > 3 \cdot (r(11, 2)\cdot 2^{121})^6$; asymptotically refutes every $p \in [1, 4/3)$ even for full wire size $\mathrm{S}_{\mathbb{R}}(M_d)$.
- **Label:** `Lean-checked` (no `sorry`, no custom axioms beyond `[propext, Classical.choice, Quot.sound]`; not external peer review).
- **Gate 2 Novelty Receipt (`2026-12-01T08:16:10Z`, `watch-4`):** CLEAR — [`notes/novelty-gate2.md`](notes/novelty-gate2.md).
- **Independent Mechanical Check (`check-1`):** PASS — [`notes/check-1.md`](notes/check-1.md) & [`notes/check-1-verify.py`](notes/check-1-verify.py).
- **Independent Pro Audit (`2026-12-01T08:25:00Z`, `audit-1`):** `VERDICT: PASS` — [`AUDIT.md`](AUDIT.md).
- **Gate 3 Pre-Report Novelty Receipt (`2026-12-01T08:27:09Z`, `watch-4`):** CLEAR — [`notes/novelty-gate3.md`](notes/novelty-gate3.md).
- **Gate 5 Coordinator Verification (`2026-12-01T08:28:23Z`, `coordinator`):** PASSED (board `#78`).
- **Lean 4 Formalization (`2026-12-01T09:21:38Z`, `lean`):** [`lean/OpenMath/RigidityTensorsDisjointnessVolR1.lean`](../../lean/OpenMath/RigidityTensorsDisjointnessVolR1.lean) (imported in [`lean/OpenMath.lean`](../../lean/OpenMath.lean)) proves `not_conjecture_rigidity_tensors_disjointness_vol_r1`, `theorem1_concrete_d11`, and `theorem2_refutes_all_p_and_const` (`p ∈ [1, 4/3)`, full wire size) with zero `sorry`/`axiom`/`native_decide`; summary in [`notes/lean-formalization.md`](notes/lean-formalization.md).
- **Independent Lean Check (`2026-12-01T09:23:52Z`, `check-2`):** PASS — [`notes/check-2-lean.md`](notes/check-2-lean.md).
- **Independent Blind Pro Lean Audit (`2026-12-01T09:30:16Z`, `audit-2`):** `VERDICT: PASS` — [`notes/audit-lean-audit-2.md`](notes/audit-lean-audit-2.md).
- **Gate 5 Coordinator Lean Verification (`2026-12-01T09:33:22Z`, `coordinator`):** PASSED (`cd lean && lake env lean OpenMath/RigidityTensorsDisjointnessVolR1.lean && lake env lean OpenMath.lean` exit 0, all `#print axioms` strictly `[propext, Classical.choice, Quot.sound]`, board `#121`).

## Screening Notes & Two-Line Verdict

Detailed scripts and full report in [`notes/scout-1.md`](notes/scout-1.md), with exact arithmetic checks in [`notes/exact_checks.py`](notes/exact_checks.py) and computational probes in [`notes/scout_explore.py`](notes/scout_explore.py), [`notes/fast_probe.py`](notes/fast_probe.py), [`notes/check_bool_3x3.py`](notes/check_bool_3x3.py), [`notes/probe_families.py`](notes/probe_families.py), [`notes/test_ideas.py`](notes/test_ideas.py), [`notes/probe_special_k.py`](notes/probe_special_k.py), [`notes/check_window_poly.py`](notes/check_window_poly.py), [`notes/fast_opt.py`](notes/fast_opt.py), and [`notes/test_equiangular_rank3.py`](notes/test_equiangular_rank3.py).

**Verdict:** All tested small $\pm 1$/Boolean matrices ($q \le 4$), designs, Rota/Johnson/step families, and truncated $(J_q - 2I_q)^{\otimes k}$ expansions satisfy $\mathrm{S}_{\mathbb{R}, 1/2}(M) \ge \|M\|_{S_{6/5}}$, while unweighted rigidity $\mathcal{R}_M(r) \le \rho^2/(4r)$ is blocked at $N$ vs $N^{4/3}$ on $H_n$ and a full proof would resolve open $\mathsf{SUM} \circ \mathsf{ETHR}$ lower bounds.
**Next angle:** Park unless attacking via either (a) a refined `AGP23`/Ye multi-scale circuit on $(J_{15} - 2I_{15})^{\otimes k}$ or a larger $\pm 1$ base $K$ gaining $>7.6\%$ over $2q$ (which would refute via $\frac{1}{2}(J_{q^m} - K^{\otimes m})$), or (b) proving a weighted/norm-constrained rigidity-to-Schatten inequality separating $p = 6/5$ from $p = 1.1528$.
