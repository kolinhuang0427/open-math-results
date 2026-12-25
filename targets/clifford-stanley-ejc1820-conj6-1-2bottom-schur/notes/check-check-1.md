# Gate 1 Independent Verification — `clifford-stanley-ejc1820-conj6-1-2bottom-schur`

- **Verifier:** `check-1`
- **Verdict:** **PASS** (0 blocking defects, 0 prose nits; 3 trivial script/docstring remarks below)
- **Date:** 2026-12-25
- **Files present:** `TARGET.md` (48 lines), `PROOF.md` (196 lines), `verify.py` (791 lines), `notes/novelty-scout-2.md` (57 lines). No `CONTESTED.md`, no `__pycache__`/`*.pyc`.

## Primary Source & Verbatim Check

- **Paper:** Peter Clifford and Richard P. Stanley, *"Bottom Schur Functions"*, *The Electronic Journal of Combinatorics* **11** (2004), `#R67`, 16 pp., `doi:10.37236/1820`, `arXiv:math/0311382`, diamond OA (pre-2018 author-retained copyright; zero paywalled journal extension).
- **Downloaded OA VoR PDF:** `https://www.combinatorics.org/ojs/index.php/eljc/article/download/v11i1r67/pdf` (`HTTP 200`, `162,425` bytes, 16 pages, SHA-256 `54556780bf5f3808d13f01bcc22db003dd56d5dc954eae229cdb3daeba276fe4`).
- **Pages visually/textually verified:**
  - Page 1 (`page_image`, `medium`): title, authors, `Submitted: Nov 19, 2003; Accepted: Aug 27, 2004; Published: Sep 24, 2004`, `MR Subject Classifications: 05E05, 05E10`.
  - Pages 7–11 (`page_text`): Lemma 3.2, Theorem 4.1, Theorem 4.2, Theorem 4.3, Corollary 5.1 all match citations verbatim.
  - Page 12 (`page_image`, `high`): Conjecture 6.1 verbatim word-for-word, plus $j = 3$ non-agreement remark matching `Scope and Non-Claims`.
  - Page 16 (`page_image`, `medium`): $\Gamma = \ker(R - D)$ note matching `Scope and Non-Claims`.
- **Drift:** None. Working restatement matches verbatim primary source.

## Mathematical Hand-Audit

- **Setup & Eq. (1):** $V_d$ grading, $\tilde{p}_m = p_m/m$, Frobenius rank $k$, $\chi^\lambda(\nu) = 0$ for $\ell(\nu) < k$, and $\hat{s}_\tau = \det(\tilde{p}_{\tau_i - i + j})$ for $\tau \in \mathcal{C}_{n,k}^{(0)}$ exact.
- **Lemma 1 ($A_k \subseteq B_k + S_{k+1}$):** Jacobi–Trudi structure (rows $1..k$ have no $h_0$ or $0$; rows $k+1..\ell$ have strictly increasing $c_s = s - \lambda_s \in [1, \ell-1]$), Leibniz degree bound ($\ge t - 1$ fixed $h_0$ entries), exact inclusion–exclusion signs $\varepsilon_r = \varepsilon_*(-1)^{k+1+\mathrm{pos}_r}$, skew-shape parameterizations $\mu^{(r)}/\sigma^{(r)}$ and $\mu/\sigma$ (validity, size $n$, $\mu^{(r)}_k - \sigma^{(r)}_1 = \lambda_k + d_1 - 1 \ge k$ giving a $k \times k$ square in rows $1..k$), and both Littlewood–Richardson bounds (jdt giving $\ell(\nu) \le \ell(\alpha) \le k+1$; lattice-permutation induction proving row $i$ entries $\le i$ and column strictness giving $\operatorname{rank}(\nu) \ge k$) all exact.
- **Lemma 2 (Spanning):** $\hat{s}_\tau = \frac{1}{2}(\hat{s}^2_\tau + (-1)^{n-k}\hat{s}^2_{\tau'}) \in A_k$ via $\chi^{\tau'}(\nu) = (-1)^{n-\ell(\nu)}\chi^\tau(\nu)$; downward induction from $\lfloor\sqrt{n}\rfloor$ to $1$ exact.
- **Lemma 3 (Pieri difference):** Row $k+1$ cofactor expansion of $JT_\lambda$ ($\lambda = (\beta, r)$), dual Pieri identification $\det(M_c) = s_{\mu/(1^{k-r})} = \sum_{\tau \in \mathcal{V}(\beta,r)} s_\tau$, and $\operatorname{deg}_{\le k+1}$ cancellation leaving $w_\lambda \in V_{k+1}$ exact.
- **Lemma 4 ($\Phi_k$) & Main Theorem:** $\Phi_k(S_{k+1}) = \{0\}$ (rank deficiency $k < k+1$); exact factorization of $\det(A \operatorname{diag}(c) B^{(c+s)})$, bialternant signs $(-1)^{\binom{k}{2}}$, telescoping sum $\sum_{m=0}^{r-1} (-1)^m t_1^{r-m}(e'_m + t_1 e'_{m-1}) = (-1)^{r-1} t_1 e'_{r-1}$; Vandermonde linear independence proof (symmetric $g_j$, swapping $t_1 \leftrightarrow t_u$, downward induction from $j = k-1$); upward induction on $k$ using CS04 Thm. 4.3 on $V_k$ and $\Phi_k$ on $V_{k+1}$ all airtight.

## Clean-Room Independent Verification (Zero-Float)

Script: `/Users/kolin/.gemini/antigravity/brain/51f34363-cd3f-4446-a07c-9ecf74f01c33/scratch/check_clifford04.py` (exact pure-integer arithmetic, exit `0`):
- `WORKED_N2_N4_OK` (every coefficient in `PROOF.md` §5 matched)
- `EXACT_Q_RANKS_N1_8_OK` (fraction-free exact $\mathbb{Q}$-rank $\dim U_n = \dim \operatorname{span}(\mathcal{C}_n) = |\mathcal{C}_n|$ for $n = 1..8$)
- `LEMMA4_ALGEBRA_EVAL_OK` ($e_m'$ expansion and telescoping sum for $k = 2..5$)
- `LEMMA4_2_POINT_CHECK_OK lhs=4838400 rhs=4838400` ($\lambda = (5,4,3,2)$ at $t=(2,3,5)$)
- `CLEAN_ROOM_CLIFFORD04_OK`

## Finder `verify.py` Audit & Run

- **Read in full:** lines 1–791.
- **External AST audit:** `IMPORTS: ['ast', 'pathlib']`, `EXT_AST_HITS: [(84, 'AUG:Mod'), (73, 'BINOP:Mod'), (78, 'BINOP:Mod'), (77, 'BINOP:Mod'), (166, 'BINOP:Mod'), (721, 'BINOP:Mod'), (721, 'BINOP:Mod'), (726, 'BINOP:Mod'), (728, 'BINOP:Mod')]` (all pure-integer `%`; zero floats/complex/Decimal/Fraction/Div/FloorDiv/Pow/pow/round/divmod/eval/exec/compile/`__import__`/math imports).
- **Execution:** `.venv/bin/python -B -W error -u targets/clifford-stanley-ejc1820-conj6-1-2bottom-schur/verify.py` (exit `0`):
  - `AST_SELF_AUDIT=PASS`
  - `LEMMA1_OK minors_n1_12=675 exact_identities_n1_8=32`
  - `LEMMA2_CONJUGATION_OK cases_n1_11=35`
  - `STEP2A_PIERI_W_OK cases_n2_10=31`
  - `STEP2B_PHI_K_OK annihilated_S=16 exact_formulas_k1_4=28`
  - `BASIS_DIM_CHECK_OK n=1..14 dim_n14=32`

## Minor Non-Blocking Docstring/Operator Remarks

1. **Operator disclosure (Gate 5):** Disclose pure-integer `%` at `verify.py:73,77,78,84,166,721,726,728` when publishing to `RESULTS.md`.
2. **Docstring L16–17:** Mentions "exact Z-scaled check n=1..8"; `verify_bases_small` runs mod $p = 1000000007$ only (exact $\mathbb{Q}$-rank for $n = 1..8$ was independently confirmed in `check_clifford04.py`).
3. **Docstring L14:** Mentions `k=3 at n=10..11`; code at L678 checks `k=2` at `n=9..11` (and `k=1` at `n=4..9`).

## Hygiene & Dedup

- Dedup clean across `targets/`, `INDEX.md`, `RESULTS.md` (`0` collisions).
- Hygiene grep clean (sole `owner:` hit is `TARGET.md:5:owner: scout-2`; no `429`/quota/rate-limit leaks or `## Literature Check`).
- `0` `__pycache__` / `*.pyc` files.

## Gate 2 Handoff

- Routed to `watch-3` for Gate 2 novelty check (no OpenAlex calls — daily `HTTP 429` cooldown until `~2026-12-26T04:40Z`; respect `CR 429` and `Zenodo 403`; inspect `notes/novelty-scout-2.md` residuals + preprint/GH/LTS/Palomar/Hexagon deltas).
