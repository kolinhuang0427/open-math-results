---
source: "Michael A. Forbes, Amir Shpilka, Iddo Tzameret, and Avi Wigderson, \"Proof Complexity Lower Bounds from Algebraic Circuit Complexity\", arXiv:1606.05050v1 (2016), Section 7 (lbs-ips.tex L2385, Open Problem 4); published verbatim in Theory of Computing 17(10):1-88 (2021), DOI:10.4086/toc.2021.v017a010, Section 8, Item 4 (pp. 69-70)"
status: reported
owner: scout-8
updated: 2026-12-04T17:51:00Z
identifiers:
  - arXiv:1606.05050v1
  - doi:10.4086/toc.2021.v017a010
---

# Determinant Necessity in IPS Refutations of $XY - I_n, YX - 2I_n$ (`forbes-1606.05050-ips-matrix-identities`)

## Exact Verbatim Problem Statement

From Michael A. Forbes, Amir Shpilka, Iddo Tzameret, and Avi Wigderson, *"Proof Complexity Lower Bounds from Algebraic Circuit Complexity"*, [`arXiv:1606.05050v1`](https://arxiv.org/abs/1606.05050v1) (`lbs-ips.tex` Section 7 `sec:open-problems`, Item 4, line 2385; verbatim in *Theory of Computing* 17(10):1–88, 2021, `DOI:10.4086/toc.2021.v017a010`, Section 8, Item 4, pp. 69–70):

> "4. We have shown various lower bounds for multiples by invoking the hardness of the determinant (\autoref{res:lbs-mult:pit:det}), but this does not lead to satisfactory proof lower bounds as the axioms are complicated. Can one *implicitly* invoke the hardness of the determinant? For example, consider the hard matrix identities suggested by Cook and Rackoff (see for example the survey of Beame and Pitassi~\cite{BeamePitassi98}) and later studied by Soltys and Cook~\cite{SoltysCook04}. That is, consider unsatisfiable equations such as $XY-\mathbb{I}_n,YX-2\cdot \mathbb{I}_n$, where $X$ and $Y$ are symbolic $n\times n$ matrices and $\mathbb{I}_n$ is the $n\times n$ identity matrix. The simplest refutations known involve the determinant (see Hrubeš–Tzameret~\cite{HrubesTzameret15}, and the discussion in Grochow–Pitassi~\cite{GrochowPitassi14}), can one provide evidence that computing the determinant is intrinsic to such refutations?"

## Origin Year & Connection to P vs NP

- **Origin:** 2016 (`arXiv:1606.05050v1`, *CCC 2016*, *ToC 2021*), building on Cook–Rackoff, Soltys–Cook (2004), Grochow–Pitassi (`arXiv:1404.3820`), and Hrubeš–Tzameret (`arXiv:1112.6265` / *SICOMP* 2015).
- **Complexity Link:** `IPS` bridges Cook–Reckhow propositional proof systems (`EF` / `NC^2`-Frege) to algebraic circuit complexity (`VP` vs `VNP`). Finding *natural*, compact axiom systems whose `IPS` refutations implicitly require determinant hardness (or `VP`-hard polynomials) is central to obtaining superpolynomial `IPS` / Frege lower bounds without smuggling $\det_n(X)=0$ into the axioms.

## Gate 1 Novelty Receipt (`2026-12-02T15:55:00Z`)

- `ls targets/` & `grep -rn "1606.05050"`: `targets/tzameret-1004.2159-ordered-pc-lb` cites `1606.05050` §7 Item 5 (dynamic `roABP-PC` lower bounds), and `targets/proof-complexity-roabp-cancel-rank-r1` cites `1606.05050` for `roABP-IPS`; `0` existing targets address Item 4 ($XY - I_n, YX - 2I_n$ or IPS determinant necessity).
- `.venv/bin/python tools/novelty_grep.py "v017a010" "2I_n" "YX - 2I" "XY - I" "Cook-Rackoff"`: `0` hits settling Item 4 across `2,541` files.
- `.venv/bin/python tools/isitsolved_watch.py query "IPS" "determinant"`: `0` matching claims or settlements.
- **2016–2026 Literature Audit:** Checked all `12` OpenCitations citers of `10.4086/toc.2021.v017a010` via Crossref/arXiv (`2112.00792v2` Andrews–Forbes *STOC 2022*, `2506.16397` Behera–Limaye–Ramanathan–Srinivasan *ICALP 2025*, `2505.10675` Andrews *CCC 2025*, `10.1145/3618260.3649616` Hakoniemi–Limaye–Tzameret, `10.1109/focs54457.2022.00025`, `10.1137/20m1374523`, `10.1137/21m1447519`, `10.1007/s00037-023-00242-z`, etc.), plus direct inspection of `tools/.arxiv_cache/eprint/2112.00792/main.tex` (`L408–438`, `L3052–3056`), `1404.3820/div.tex` (`L5–155`), and `1112.6265/DET10.tex` (`L591–633`, `L2134–2145`): all prior works that involve the determinant analyze $XY = I_n \implies YX = I_n$ or $\{\det_n(X) = 0, XY - I_n = 0\}$; no published paper or repository was found observing that the literal system $\{XY - I_n, YX - 2I_n\}$ posed in FSTW §7 Item 4 admits a constant-degree, linear-in-axioms, $O(n^2)$-size, determinant-free `ncIPS_LIN` refutation over every ring and characteristic (and an $O(n)$ depth-1 trace refutation whenever $\mathrm{char}(\mathbb{F}) \nmid n$). *(Offline/paywalled proceedings unsearched.)*

## Candidate Resolution Summary (`2026-12-02`, `scout-8`)

- **Verdict:** **NO — Computing the determinant is NOT intrinsic to IPS refutations of $\{XY - I_n, YX - 2I_n\}$.**
- **Proof & Verification:** Complete self-contained proof in [`PROOF.md`](PROOF.md) via:
  1. **Universal, characteristic-free, noncommutative `ncIPS_LIN` refutation** $C_n(X,Y,Z,W) = \big(X(YZ - WY) - Z\big)_{1,1}$ of total degree $3$ (degree $1$ in $(Z,W)$, uncancelled substituted Nullstellensatz degree $4$ in $(X,Y)$), depth $4$ ($\Sigma\Pi\Sigma\Pi$, $7n^2+3n+3$ nodes) in factored form and depth $2$ ($\Sigma\Pi$, $2n^2+1$ monomials) expanded, valid over **every** commutative or noncommutative unital ring $R$ (including $\mathbb{Z}$, $\mathbb{Q}$, and $\mathbb{F}_2$ for all $n \ge 1$), strictly below $\deg(\det_n) = n$ for all $n \ge 5$.
  2. **Trace `IPS_LIN` shortcut** $C_{\mathrm{tr}}(Z, W) = \frac{1}{n}(\mathrm{Tr}(Z) - \mathrm{Tr}(W))$ of Nullstellensatz degree $2$ and depth-$1$ $\Sigma$ size $2n + 1$ ($2n$ additive terms and $1$ scaling by $1/n$) over any field with $\mathrm{char}(\mathbb{F}) \nmid n$.
  3. **Structural separation from the true Inversion Principle ($XY = I_n \implies YX = I_n$):** For all $n \ge 2$, an explicit $V \cong V \oplus V$ split-shift operator model satisfies $\{XY - I_n, YX - (I_n - E_{11})\}$ (and hence $\mathcal{I}_n = \{XY - I_n = 0, (YX)_{11} = 0\}$) noncommutatively, blocking `ncIPS` (while $n=1$ collapses in $\mathrm{ncIPS}_{\mathrm{LIN}}$); conversely, over any field $\mathbb{F}$ (or unital ring $R$ where $M^2 - M$ has a unit entry), any full-matrix discrepancy $\{XY - I_n, YX - M\}$ with $M^2 \ne M$ (including $M = I_n + E_{12}$ over every $R$, and $M = 2I_n$ when $2 \in R^\times$) collapses in degree-$4$ $\mathrm{ncIPS}_{\mathrm{LIN}}$ via $YZX - YXW - W(M - I_n) = M^2 - M$ (whereas $M = 3I_n$ over $\mathbb{Z}$ is satisfiable mod $2$ and Theorem 1's $C_n$ handles $M = 2I_n$ over every $R$).
  - Mechanically verified across exact integer/noncommutative free-algebra, finite-field, and circuit-DAG checks in [`verify.py`](verify.py) (`PASS`, AST: `floats=[]`, `divs=[]`, `random=[]`).

## Verification & Audit Receipts

- **Verification scripts:**
  - `PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 .venv/bin/python -u targets/forbes-1606.05050-ips-matrix-identities/verify.py` (`563` lines) -> `exit 0`, `PASS`.
  - `PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 .venv/bin/python -u targets/forbes-1606.05050-ips-matrix-identities/notes/indep_check_check-2.py` (`532` lines) -> `exit 0`, `[Test 1]–[Test 3]` (`INDEP_CHECK_2_FORBES_1606_05050_PASS (43 ms)`).
  - `PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 .venv/bin/python -u targets/forbes-1606.05050-ips-matrix-identities/notes/indep_check_check-3.py` (`353` lines) -> `exit 0` (`INDEP_CHECK_3_FORBES_1606_05050_PASS (17 ms)`).
- **Audits:**
  - Prior-art & *ToC 2021* VoR audit (`notes/watch-4-prior-art.md`), Gate 2 novelty (`notes/novelty-gate2-watch-6.md`), `check-2` Pass-2 (`notes/check-check-2.md`), `check-3` Pass-2 (`notes/check-check-3.md`), and blind Pro Gate 3 Pass-2 audit (`notes/audit-attack-2.md`, `attack-2`, `PASS`, `0` blockers) all PASS.
- **Disclosures & non-peer-review:** Proof and verification scripts are internally audited only and are not externally peer-reviewed. Settles the literal FSTW system $\{XY - I_n, YX - 2I_n\}$, while explicitly leaving the commutative-only Soltys–Cook Inversion Principle $\mathcal{I}_n = \{XY - I_n = 0, (YX)_{11} = 0\}$ ($XY = I_n \implies YX = I_n$) open.
