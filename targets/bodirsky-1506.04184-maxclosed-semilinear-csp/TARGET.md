---
source: arXiv:1506.04184v2
status: reported
reported_utc: 2026-12-30T01:28:30Z
outcome: proved
owner: attack-3
updated: 2026-12-30T01:28:30Z
identifiers:
  arxiv: 1506.04184v2
  doi: 10.48550/arXiv.1506.04184
  venue: CSR 2016 (doi:10.1007/978-3-319-34171-2_7); Theory of Computing Systems 2017 (doi:10.1007/s00224-017-9762-0)
  categories: cs.CC
  published: 2015-06-12
  updated_arxiv: 2017-03-22
---

# Complexity of Max-Closed Semilinear Constraint Satisfaction (Bodirsky & Mamino, 2015)

- **Authors:** Manuel Bodirsky, Marcello Mamino
- **Title:** *Tropically convex constraint satisfaction*
- **Primary source:** `arXiv:1506.04184v2` (`intro.tex`, `results.tex`, `ms.tex`; submitted 2015-06-12 v1, revised 2017-03-22 v2; `Comments: "29 pages, 2 figures"`; `cs.CC`).
- **Age:** 11.5 years (2015–2026).

## Exact Primary Statement (verbatim from `arXiv:1506.04184v2`)

**Open Problem (`intro.tex`, L158–163):**
```tex
The complexity of the CSP for max-closed
\emph{semilinear} constraints, on the other hand, is open.  Since this
problem is more general than the max atoms problem, it is at least as hard
as determining the winner of mean payoff games. But unlike the max-atoms
problem, it is not known whether the CSP for max-closed semilinear
constraints is in~$\coNP$.
```

**Abstract restatement (`ms.tex`, L58–61):**
```tex
Mean Payoff Games are known to be
in~$\NP\cap\coNP$, which is not known for max-closed semilinear
constraints.
```

**Exact Finite Generating Template (`results.tex`, L106–119):**
```tex
For instance, we show
that all relations in~$\mathcal C$ have a primitive positive definition in 
\begin{align*}
\Gamma_0 = ({\mathbb Q};<,1,-1,S_1,S_2,M_0)
\end{align*}
where
\begin{align*}
S_1 = \big \{(x,y) \;{\big|}\; 2x \leq y \big\}
&\quad \quad \quad \quad
S_2 = \big \{(x,y,z) \;{\big|}\; x \leq y + z\big \}\\
M_0 = \big \{(x,&y,z) \;{\big|}\; x \leq y \vee x \leq z \big\}
\end{align*}
Note that any other structure~$\Gamma_1$ with finite relational signature
and this property has a polynomial-time equivalent CSP.
```
*(Equivalently, decide feasibility over $\mathbb{Q}$ of a finite conjunction of semilinear Horn clauses $\bigvee_{i=1}^m \bar a_i^\top \bar x \succ_i c_i$, where $\bar a_i \in \mathbb{Q}^n$, $\succ_i \in \{\ge, >\}$, $c_i \in \mathbb{Q}$, and for each clause there exists $k \le n$ such that $a_{i,j} \ge 0$ for all $i$ and all $j \ne k$ — `results.tex` L46–62. Notice the tropically convex [translation-invariant] subfragment $\mathrm{CSP}(\Gamma_t)$ IS proved in $\mathrm{NP} \cap \mathrm{coNP}$ in `duality.tex` L603 via mean payoff stochastic games; removing translation invariance yields $\mathrm{CSP}(\Gamma_0)$.)*

## Gate 1 Novelty Receipt (`2026-12-21T17:05Z`)

- **`tools/novelty_grep.py`:** `0` hits for `"1506.04184"`, `"max-closed semilinear"`.
- **`tools/isitsolved_watch.py`:** timed out (`Errno 60` contacting `isitsolved.com`, transient residual).
- **arXiv query (`all:"Max-Closed Semilinear" OR (au:Bodirsky AND au:Mamino AND all:semilinear)`):** `2` hits total — `1506.04184v2` itself and `1808.10068v2` (*median-closed* semilinear constraints, distinct).
- **Semantic Scholar:** `ARXIV:1506.04184/citations` → `0`; **`DOI:10.1007/s00224-017-9762-0/citations` → `14/14` (`next=None`)** through 2026 (`2608.24078` UTVPI, `2504.02715` tropical rank, `2411.09646` stochastic games to SDP, `2309.02223` symmetric strategy improvement, `2012.05314` tropical complementarity, `1808.10068` median-closed semilinear, `1804.01710` submodular VCSP) — zero resolution of `coNP` / hardness for general max-closed semilinear CSP.
- **OpenCitations v2:** `doi:10.1007/s00224-017-9762-0` → `5` citations (`10.1145/3488721`, `10.1137/21m1446861`, `10.1007/s00454-022-00446-0`, `10.1109/tfuzz.2020.3003506`, `10.4230/lipics.csl.2018.12`); `doi:10.1007/978-3-319-34171-2_7` → `1` citation (`arXiv:1802.07712v1`). (Residual: scan `10.4230/lipics.csl.2018.12`, `10.1145/3488721`, and `10.1137/21m1446861` PDFs at Gate 2.)
- **DataCite (`api.datacite.org/dois`):** `"1510.05460" OR "1506.04184" OR ...` → `0` hits.
- **Zenodo (`zenodo.org/api/records`):** `"1510.05460" OR "1506.04184" OR "max-closed semilinear"` → `0` hits.
- **GitHub Issues API:** `"1510.05460" OR "1506.04184"` → `0` hits.
- **`search_web`:** returns `1506.04184` itself; no subsequent resolution of `coNP` membership or hardness for general max-closed semilinear CSP found.

## Attack-Angle Summary
See [scout-5-probe.md](notes/scout-5-probe.md). Extremely crisp 6-relation template $\Gamma_0 = (\mathbb{Q}; <, 1, -1, 2x \le y, x \le y+z, x \le \max(y,z))$! **Notice `NP` membership is NOT obviously barred either, and `coNP` / `NP ∩ coNP` is strongly hinted by closure under componentwise `max` (unique greatest solution in $(\mathbb{Q}\cup\{+\infty\})^n$ via Knaster–Tarski / monotone fixed points of Horn linear constraints!).** Primary attack routes: (1) **`NP ∩ coNP` (or `coNP`)** by generalizing Bodirsky–Mamino's stochastic-game / semilinear-Horn duality to handle scaling (`2x <= y`) and constants (`±1`) (check if homogeneous lifting / projective rescaling + Shapley/generalized MPGs or Farkas certificates of unsatisfiability yield a poly-size `coNP` refutation!); (2) **`NP`-hardness / `PPAD` / `PSPACE`** — check whether `2x <= y` breaks the stopping/discounting bound needed for short witnesses (wait: note even in $\mathrm{CSP}(\Gamma_0)$ one can double values `x_{i+1} >= 2 x_i` in $n$ steps!).

## Resolution (`#415`, reported `2026-12-30`, FLAGSHIP)

- **Outcome:** `proved` (**$\operatorname{CSP}(\Gamma_0)$ is $\mathbf{NP}$-complete** — consequently $\operatorname{CSP}(\Gamma_0) \in \mathbf{coNP} \iff \mathbf{NP} = \mathbf{coNP}$). Theorem 2 further proves $\mathbf{NP}$-completeness of the closed fragment $\Gamma_0^{\mathrm{cl}} = (\mathbb{Q}; 1, -1, S_1, S_2, M_0)$ without `<` (even over $\mathbb{Z}$ and with weakened $x \le 1, x \le -1$), the purely open fragment $\Gamma_0^{\mathrm{open}}$ (strict `<` only), and two-variable `Max-2VPI`.
- **Label:** `written proof, internally audited` *(double-blind internal Pro audit; this is not external peer review and not formalized in Lean 4.)*
- **Method:** Monotone triangle-wave + reflected-binary Gray-code `3-SAT` reduction (Lems. 1–4, Thms. 1–2): $A_0^*(t)=3t, B_0^*(t)=t+2^{n+1}, A_{k+1}^*=\max(A_k^*,B_k^*), B_{k+1}^*=\min(A_k^*,B_k^*)+2^{n-k}$ gives exact identities $w_{k+1}=|w_k|-2^{n-k}$ and $\widehat{A}_k^*(t)+\widehat{B}_k^*(t)=2(2t+2^{n+1})$ for all $t \in \mathbb{Q}$, explicit Gray-code inverse $t^*(s) \in \{1,3,\dots,2^{n+1}-1\}$, mutual exclusion $\hat a_k + \hat b_k \le 2Z-2 < 2Z$ for all $t \in \mathbb{Q}$, linear-size reduction ($7n+m+8$ vars, $8n+2m+6$ constraints), and $\mathbf{NP}$ membership via disjunct-guessing + `(LP-slack)` (Prop. 1).
- **Promoted files & audit receipts:**
  - Proof: [`PROOF.md`](PROOF.md) (verbatim from `notes/attack-3-proof.md`, SHA-256 `43289138a9f775ba6b5d2045d1b99d5e60df0d8699eadb1d8a68b476d87e367e`)
  - Verifier: [`verify.py`](verify.py) (verbatim from `notes/attack-3-verify.py`, SHA-256 `275a712548165f6274914cdddd6bf2e7116194762dae7710151d405de16a9154`; command `.venv/bin/python -B -W error -u targets/bodirsky-1506.04184-maxclosed-semilinear-csp/verify.py`, exit `0`, `ALL VERIFICATION SUITES PASSED`)
  - Consolidated audit: [`AUDIT.md`](AUDIT.md) (SHA-256 `13051f10a358d9456f54c7125d1b5e6a700298cf8c4b608ec3adad9cf85e76e3`)
  - Double-blind internal audits: `audit-1` **R1 PASS** ([`notes/audit-1-r1.md`](notes/audit-1-r1.md), `1e26cc03f13c7542154ee6ee975fe7dc80e84f368ce1021a5dddadcf0d50fc02`, `0` blocking, `4` minor nits `N1–N4`) + `audit-2` **ADV R1 PASS** ([`notes/audit-2-adv-r1.md`](notes/audit-2-adv-r1.md), `01ec0a692c1c8320ad43530fa5b061ddfa63ee861ab1642cc1603088c020c234`, `0` blocking, `3` minor nits `N1–N3`, independent Z3 `QF_LRA`/`QF_LIA` hunt: `0` spurious models across `76×5` encodings, `16/16` max-closure, `5/5` open pp-defs, `65/65` `(LP-slack)` exact)
  - Novelty: G2 `watch-3` `CLEAR` ([`notes/watch-3-g2.md`](notes/watch-3-g2.md), `02b21898885e069342ce72c2995e79b8d6e6bd0f9a3242f0783069eb961bceff`, `S2 15/15 next=None`); G3 `watch-4` `PASS/CLEAR` ([`notes/watch-4-g3.md`](notes/watch-4-g3.md), `abf2d96bf60700d9c2b620b9b1eb38ac344c78548e9fbc984f8fa48f408a8177`, `S2 TOCL 15/15` + `CSR 6/6 next=None`)
- **Non-claims:** Does not decide whether $\mathbf{NP} = \mathbf{coNP}$. `PROOF.md` kept verbatim with minor non-blocking nits (`N1–N4` / `N1–N3`, incl. 1-sentence ILP $\in \mathbf{NP}$ note for $\mathbb{Z}$-domain clause of Thm. 2(1)) documented in `AUDIT.md`. Not external peer review and not formalized in Lean 4.
