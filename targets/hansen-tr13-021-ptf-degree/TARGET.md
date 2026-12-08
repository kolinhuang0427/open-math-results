source: https://eccc.weizmann.ac.il/report/2013/021 (ECCC TR13-021, Feb 5, 2013; later MFCS 2013 & Information and Computation 240:56-73, 2015)
status: reported
owner: attack-154
updated: 2026-12-08T18:04:00Z
identifiers: [ECCC:TR13-021, "Info. Comput. 240 (2015) 56-73", "Hansen-Podolskii-2013-S4"]

# Hansen–Podolskii (2013) §4: Degree Upper Bounds for General-Domain PTFs of Fixed Length

## Primary-Source Statement

From Kristoffer Arnsfelt Hansen and Vladimir V. Podolskii, *"Polynomial threshold functions and Boolean threshold circuits"*, Electronic Colloquium on Computational Complexity (ECCC), Report No. 21 (2013), **Section 4 ("Weights and Degree"), p. 11 (PDF p. 12)**:

> "Currently we are unable to give an upper bound on the degree required to compute a Boolean function given a bound on the length. That is, we don’t know if $\mathsf{PTF}_{1,2}(\mathrm{poly}(n), d(n)) = \mathsf{PTF}_{1,2}(\infty)$ for any function $d(n)$, and in particular we don’t know if $\mathsf{PTF}_{1,2}(\mathrm{poly}(n)) = \mathsf{PTF}_{1,2}(\infty)$, though as we have indicated we believe the latter to be false."

And specifically for constant length $s \ge 4$ (**Section 4, p. 11 / PDF p. 12**, directly contrasting with Proposition 16 on pp. 13–14 which proves degree $n^{O(n)}$ for length $s = 3$):

> "We currently know of no method to bound the degree and weight simultaneously in terms of the length. Note that the proof of Proposition 4 together with the upper bound $n^{O(n)}$ on the weight of linear threshold functions [21] imply that for any PTF $P$ of constant length there is another PTF $P'$ of constant length and degree $n^{O(n)}$ computing the same function. However the precise length of $P'$ is exponential in the length of $P$. We are able to avoid the exponential increase only for length 3, and we feel the proof of this gives some indications about the difficulty of the general problem."

### Concrete Subproblem (Tractable Entry Point)
- **Length $s = 4$ (and general constant $s$):** Does every Boolean function $f \in \mathsf{PTF}_{1,2}(s, \infty)$ admit a PTF **of the same length $s$** (without Proposition 4's $2^{O(s^2)}$ length blowup) with degree at most $n^{O(n)}$, or $2^{\mathrm{poly}(n)}$, or *some* explicit upper bound $d_s(n)$? Equivalently, in exponential form $E(x) = \sum_{j=1}^s w_j 2^{l_j(x)}$ ($l_j$ affine integer forms), can weights $w_j$ and exponent coefficients $l_j$ be bounded simultaneously in terms of $s$ and $n$?
- **Known bounds in TR13-021:**
  - Length $s = 2$: $\mathsf{PTF}_{1,2}(2, \infty) = \mathsf{THR}$ (Prop. 1), hence degree $n^{O(n)}$ via Muroga.
  - Length $s = 3$: any length-3 PTF over $\{1,2\}^n$ is equivalent to a length-3 PTF of degree $n^{O(n)}$ (Prop. 16).
  - Constant length $s \ge 4$: degree lower bound $2^{\Omega(n^\epsilon)}$ for $\mathsf{OMB}_n$ (Thm. 17), while Prop. 14–15 relate weight $W$ and degree $d$ individually ($W \le s^{s/2} 2^{ds}$ and $d \le (sn+1)(sn)^{sn/2} \lceil \log_2 s + \log_2 W \rceil^{sn}$).
  - Polynomial length: $\mathsf{PTF}_{1,2}(\mathrm{poly}(n)) = \mathsf{THR} \circ \mathsf{MAJ}$ (Thm. 5), and $\mathsf{PTF}_{1,2}(\mathrm{poly}(n)) \subsetneq \mathsf{PTF}_{1,2}(\infty)$ unless $\mathsf{THR} \circ \mathsf{THR} \subseteq \mathsf{THR} \circ \mathsf{MAJ} \circ \mathsf{AND}_2$ (Prop. 10).

## Gate 1 Novelty Receipt
- **Local & `isitsolved` search (`2026-11-29T03:28Z`):**
  - `.venv/bin/python tools/novelty_grep.py "Hansen" "Podolskii" "PTF" "max-plus" "TR13-021"` -> `78 lines across 37/1721 files`; zero hits on Hansen–Podolskii `TR13-021` or general-domain `PTF_{1,2}` degree bounds (only unrelated Aouchiche–Hansen graph conjectures, `AVG-sensitivity` of PTFs, and 2026 ECCC papers by Hansen / Podolskii on proof complexity).
  - `.venv/bin/python tools/isitsolved_watch.py query "Polynomial threshold functions" "max-plus" "PTF"` -> `PTF` had `counts={}` (`0` hits); `"Polynomial threshold functions"` hit only `IIS-C-0305` / `IIS-C-1183` (average sensitivity); `"max-plus"` hit unrelated combinatorics/optimization (`0` hits on PTFs).
- **Targets directory check:** No existing folder in `targets/` covers `hansen` / `podolskii` / `tr13-021` / `ptf-degree`.
- **Literature check (`search_web`, `2026-11-29T03:25–03:29Z`):** Confirmed publication in MFCS 2013 and *Information and Computation* 240 (2015) pp. 56–73; no subsequent resolution found for either the fixed-length $s \ge 4$ degree upper bound or $\mathsf{PTF}_{1,2}(\mathrm{poly}(n)) \stackrel{?}{=} \mathsf{PTF}_{1,2}(\infty)$.

## Gate 2 Novelty Receipt
- Passed by `watch-i` at `2026-12-07T16:33:42Z` — see `notes/novelty-gate2.md` (`0` collisions across OpenCitations, ECCC 2026, live arXiv, `hexagonmath`, AI repos, `isitsolved`, `lefttosolve`, `viXra`). Additional near-miss audit by `attack-154` recorded in `notes/attack-154.md`.

## Candidate Resolution (`attack-154`, `2026-12-07T17:10Z`)
- **Deliverables:** `PROOF.md` (self-contained written proof, not yet audited/peer-reviewed), `verify.py` (pure-stdlib exact-arithmetic verifier), `notes/attack-154.md`.
- **Main Result (Theorem 1 & Corollaries 1–3 in `PROOF.md`):** Eliminating real weights first via chirotope sign-separation (Gordan/Carathéodory/Laplace cofactors) and applying a minor-block linear system ($c = \lceil \log_2(r!) \rceil$, $N = (r-1)n$ variables) with pointed-polyhedron integer reduction proves that every $f \in \mathsf{PTF}_{1,2}(s, \infty)$ ($s \ge 2$) admits an equivalent strict integer PTF of length at most $s$, degree at most $d(n, s) = n(\lceil \log_2(s!) \rceil + \sqrt{(s-1)n})((s-1)n)^{(s-1)n/2} = 2^{\frac{s-1}{2}n\log_2((s-1)n) + O(\log(sn))}$, and simultaneous integer weight at most $s^{s/2} 2^{(s-1)\deg(P')} \le s^{s/2} 2^{(s-1)d(n,s)}$ (and exact length $s$ via padding at degree $\le \max(\deg(P'), s-1)$ and weight multiplied by $2^s$).
  - Generalizes and sharpens TR13-021 Proposition 16 from $s = 3$ to **all** constant lengths $s \ge 1$ ($\deg \le n^{O(n)}$) with zero length blowup.
  - Resolves the explicit degree-bound question for polynomial length: $\mathsf{PTF}_{1,2}(\mathrm{poly}(n), 2^{\mathrm{poly}(n)}) = \mathsf{PTF}_{1,2}(\infty)$ (and unconditionally $\mathsf{PTF}_{1,2}(s, \infty) = \mathsf{PTF}_{1,2}(s, 2^{n^2 2^n})$ for all $n \ge 2, s \ge 1$).
  - Extends verbatim to same-sign integer-ratio domains $\{a, ma\}^n$ ($m \ge 2$).
  - Explicitly open (not claimed): $\mathsf{PTF}_{1,2}(\mathrm{poly}(n), \mathrm{poly}(n)) \stackrel{?}{=} \mathsf{PTF}_{1,2}(\infty)$.
- **Verification command:** `.venv/bin/python -W error -u targets/hansen-tr13-021-ptf-degree/verify.py` (prints `PASS`).

## Screening Artifacts
- `notes/scout-1-screen.md` — algebraic obstruction analysis at $s=4$ ($d_1 + 2d_3 = d_4 + 2d_2$, `296/625` unrealizable dyadic gap tuples), exact $n=3,6$ LP probe summary, and attack plan.
- `notes/probe_ptf_degree.py` — initial $n=3,4$ sampling and `PARITY_3` LP verification.
- `notes/probe_ptf4_obstruction.py` — HiGHS LP test of $(u,v,w) \in [1,2)^3$ gap realizability (`329/625` feasible, `296/625` infeasible), exact $n=3$ symmetric PTF minimum degree classification (`PARITY_3` min length 4, deg 9), and `OMB_3 o AND_2` ($n=6$) tests.
- `notes/novelty-gate2.md` — Gate 2 novelty receipt (`watch-i`).
- `notes/attack-154.md` — attack log and near-miss literature check.
