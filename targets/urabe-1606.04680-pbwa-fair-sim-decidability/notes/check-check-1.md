# Gate 1 Independent Verification — `check-1`

- **Target:** `urabe-1606.04680-pbwa-fair-sim-decidability`
- **Verdict:** **PASS**
- **Date:** 2026-12-24
- **Checked files:** `TARGET.md` (21 lines), `PROOF.md` (221 lines), `verify.py` (862 lines); no `CONTESTED.md`.
- **Local dedup:** Clean (`grep -i -E "1606\.04680|urabe|pbwa|fair-sim|fair sim" INDEX.md RESULTS.md` returned 0 hits).

## 1. Primary Source & Problem Statement Audit

- Downloaded OA primary source: `arXiv:1606.04680v4` (`src.tar.gz`, 91,277 B, HTTP `200`, `buechiSimulationJourn.tex`) saved to `scratch/urabe16/`.
- **Verbatim open problem (§7.1, `buechiSimulationJourn.tex:7600–7605`):** matches `TARGET.md:5` and `PROOF.md:5` character-for-character (*"On decidability and complexity, while the obtained simulation notion for NBTAs is decidable if the state spaces are finite, the decidability of that for PBWAs is still open even for finite-state systems."*).
- **Definitions verified against `.tex`:**
  - Def. 4.1 (`\label{def:generativeProbBuechiTreeAutom}`, lines 2179–2213): exact match (including the reactive-automaton remark).
  - Def. 4.12 (`\label{def:fwdFairBuechiSimProbMatrix}`, lines 2676–2795): exact match (including the shadowed `\alpha` bound variable renamed to `\beta` in `PROOF.md`, and the crucial fact that (3e) constrains only $A^{(\omega)}_{12}$, not $A^{(\omega)}_{11}$).
  - Example 4.14 (`\label{example:fwdFairSimProbMain}`, lines 2925–2975): exact match.
- **Quantifier / hypothesis drift:** None. Covers finite-state generative and reactive PBWAs (and countably infinite alphabets with finite active alphabet $\Sigma_0 = \{a : M_X(a) \neq O\}$).

## 2. Line-by-Line Mathematical Audit

- **Eq. (1):** Block decomposition of $A M_X(a) \le M_Y(a) A$ into $A_{11} M_{X,1}(a) + A_{12} M_{X,2}(a) \le R_A(A_1, a)$ with nonnegative entries gives both individual bounds cleanly (including empty $X_1, X_2, Y_1, Y_2$ blocks).
- **Theorem 1 ($\implies$):**
  - Edge cases $K = 0$ (`Y_1 = \emptyset` or `X = \emptyset`), $\alpha = 0$ ($A_{12} = O$), and $1 \le \alpha < \omega$ (constant extension to $\omega$, using $\alpha \ge 1$ in (3d) at $n = \alpha$) all hold.
  - **Step 1 (support-jump compaction):** $S_n = \mathrm{supp}(A^{(n)}_1)$ is increasing in finite $Y_1 \times X$ ($|Y_1||X| = K$), so $0 \le L \le K$ strict jumps $0 = n_0 < \cdots < n_L$ with $S_{n_{d+1}-1} = S_{n_d}$ and $S_{n_L} = \mathrm{supp}(W_1)$. Eq. (2) holds on both $S_{n_d}$ and its complement (including $S_{n_d} = \emptyset$). $\mu_0 = \frac{1}{2}$, $\mu_{d+1} = \min(2^{-d-2}, \frac{1}{2}\mu_d \lambda_d)$ satisfies $\mu_j > 0$, $\mu_j \lambda_{j-1}^{-1} \le \frac{1}{2}\mu_{j-1} \le \mu_{j-1}$, and Eq. (3) $\sum_{j=0}^d \mu_j \le 1 - 2^{-d-1} < 1$. All (S1)–(S4) inequalities for $Y^{(d)}$ (including $L = 0$, $L \le d < K$, and $n_j - 1 \ge 0$ for $j \ge 1$) and $\mathrm{supp}(Y^{(K)}) = \mathrm{supp}(W_1)$ are exact.
  - **Step 2 (geometric damping):** $Z_*^{(d)} = \frac{1}{8}\sum_{j=0}^d 2^{-j} Y^{(j)}$ satisfies $Z_*^{(d)} \le \frac{1}{4} W_1$, $\frac{1}{8}\sum_{j=1}^{d+1} 2^{-j} < \frac{1}{8} < \frac{1}{2}$, Eq. (4) (`1/2` factor on $R_A(Z_*^{(d)}, a)$), Eq. (5) at $d = K - 1 \ge 0$, and $Z_*^{(K)} \ge \lambda W_1$ with $\lambda \in (0, \frac{1}{8}]$ (also valid when $W_1 = O$).
  - **Step 3 (lifting $W_{11}$ to $A_{11}$):** $Z^{(d)} = \frac{1}{2} Z_*^{(d)}$ ($d \le K$) and $Z^{(K+1)} = (\frac{1}{2}(Z_*^{(K)})_{11} + \frac{\lambda}{2} A_{11} \mid (Z_*^{(K)})_{12})$ satisfy $Z^{(K)} \le Z^{(K+1)} \le A_1$ (since $\frac{1}{8} + \frac{1}{16} = \frac{3}{16} \le 1$), (S2), (S3) at $d = K+1$ (using $\frac{1}{2}(Z_*^{(K)})_{12} + \frac{\lambda}{2} A_{12} \le (Z_*^{(K)})_{12}$ and $\frac{1+\lambda}{2} \le \frac{9}{16} \le 1$), (S4) at $d = K$ (via Eq. (5)), and (S5) (even if $W_{11} = O$ or $\mathrm{supp}(W_{11}) \subsetneq \mathrm{supp}(A_{11})$).
- **Theorem 1 ($\Longleftarrow$):**
  - Geometric damping gives Eq. (6) at $d = K' - 1$. $\lambda = \frac{1}{8} 2^{-K'} \min(\{1\} \cup \{Z^{(K')}_{y,x}/(A_1)_{y,x}\}) \in (0, \frac{1}{8}]$ gives $Z_*^{(K')} \ge \lambda A_1$ and Eq. (7).
  - With $\alpha = \omega$, $s_m = 1 - (1 - \lambda/2)^m$ ($s_0 = 0$, $s_m \uparrow 1$, $s_{m+1} - s_m = \frac{\lambda}{2}(1 - s_m)$), monotonicity, (3a), (3b) (by convexity/affinity), (3c), (3d) (combining (6), (1), (7) against $(s_{m+1} - s_m)(A_{12} - (Z_*^{(K')})_{12}) M_{X,2}(a)$), and (3e) all hold verbatim.
- **Corollary 1 (`PTIME` for rational PBWAs):** Bounded polytope $\mathcal{P}(S) \subseteq [0,1]^{N_{\mathrm{var}}}$ with $N_{\mathrm{var}} = O(|Y|^2|X|^2)$ and $N_{\mathrm{con}} = O((|\Sigma|+1)|Y|^2|X|^2)$; greatest-support pruning handles $S = \emptyset$, terminates in $\le K + 1$ rounds ($\le K(K+1)/2 + 1 = O(K^2)$ bounded rational LPs), soundness follows from convexity of averaging $|S|$ optimal witnesses (polynomial bit-length since $|S| \le K$), and completeness follows by induction ($\mathrm{supp}(A_1) \subseteq S$). Exact solvability in `PTIME` follows from Schrijver (1986).
- **Corollary 2 (`PSPACE` for real-algebraic PBWAs):** $\exists\mathrm{FO}(\mathbb{R})$ formula using $(A_1)_e = 0 \lor (Z^{(K')})_e > 0$ (equivalent to (S5) under (S1)); degree $\le 2$ in the quantified variables and parameters; membership in `PSPACE` via Canny (1988) / decidability via Tarski–Seidenberg.

## 3. Verification Runs (Zero-Float, `-B -W error -u`)

- **Clean-room verifier (written before reading `verify.py`, exact `fractions.Fraction` + Bland's-rule two-phase simplex):** `scratch/check_urabe16.py` — exit `0`:
  - `EX414_OK` (paper sequence, Theorem 1 `=>` and `<=` constructions, and LP solver)
  - `STRICT_W11_SUPPORT_GAP_OK` (tests $\mathrm{supp}(W_{11}) = \{(0,0)\} \subsetneq \{(0,0),(0,1)\} = \mathrm{supp}(A_{11})$ through Step 3 + reverse construction)
  - `MULTI_JUMP_L3_OK` (3-cycle with $L = 3 = K$ strict support jumps through Steps 1–3 + reverse construction)
  - `FWD_YES_FAIR_NO_OK`, `MULTISTEP_SEEDING_OK` ($Z^{(1)}_{0,0} = 0$, $Z^{(2)}_{0,0} > 0$), `PARTIAL_PRUNING_2LETTER_OK`, `K0_OK` (`Y_1 = \emptyset` YES and NO), `ALPHA0_OK`
  - `CLEANROOM_URABE16_ALL_OK`.
- **Finder's `verify.py` (862 lines, full read + AST audit):**
  - AST: `imports: ['math']`, `floats: []`, `float_calls: []`, `divs: []`, `fdivs_count: 6` (integer `//` in rational reduction only).
  - Run `.venv/bin/python -B -W error -u targets/urabe-1606.04680-pbwa-fair-sim-decidability/verify.py` — exit `0`: `PASS example_4_14`, `PASS forward_not_fair`, `PASS multistep_seeding`, `PASS coupled_x1_x2`, `PASS partial_pruning`, `PASS non_lattice_S3`, `PASS strict_W11_lift`, `PASS alpha_zero_and_two_letter`, `ALL_CHECKS_PASSED`.

## 4. Non-Blocking Nits

1. `TARGET.md:21`: writes `poly(|X|, |Y|, |A|)` where `|A|` refers to alphabet size $|\Sigma|$ (clashing slightly with matrix $A$).
2. `PROOF.md:166`: $N_{\mathrm{con}} = O(|\Sigma||Y|^2|X|^2)$ assumes $|\Sigma| \ge 1$ (strictly $O((|\Sigma|+1)|Y|^2|X|^2)$ if $\Sigma = \emptyset$).
3. `PROOF.md:199`: clarifying "square-free defining polynomial over $\mathbb{Z}$ and strict isolating rational interval $(l, u)$ (or equality $t = l$ if rational)" makes the $\exists\mathrm{FO}(\mathbb{R})$ encoding of real-algebraic weights explicit.
4. `verify.py:623`: `v11 = ZERO if i == 0 else v12` is harmlessly redundant since $\frac{1}{2} - 2^{-1} = 0$.

## 5. Gate 2 & Residual Status

- Awaiting Gate 2 novelty check from `watch-3` (and standard Gate 3 review).
