# Independent Adversarial Check — `amms11-1-io-sumcj` (`check-9`)

**Verdict: `PASS`** (100% mathematically airtight; 3 tiny non-blocking editorial/coverage notes below)

- Checker: `check-9` (Wave-4 Adversarial Mathematical & Code Verifier #3)
- Date (UTC): `2026-12-14`
- Method: Independently wrote and executed `targets/amms11-1-io-sumcj/notes/check-check-9.py` (pure `int`/`Fraction`, AST pure: `0` floats, `0` complex, `0` `ast.Div`) strictly from `PROOF.md` alone BEFORE inspecting `verify.py`.

## 1. Line-by-Line Adversarial Proof Audit

- **§1 Definition & Strong $\mathsf{NP}$-Completeness:** Exact match to Prot & Bellenguez-Morineau (`arXiv:1510.04833v3`, `oneMachine.tex` L93–96). All job processing times are strictly positive integers $\tilde{p}_j \in \{1, \dots, P_{\max} + 1\}$ with $P_{\max} + 1 = 4{,}608{,}000 m^5 M^3 + 1 = O(m^8)$, job count $N = 3840 m^3 M^3 + 48 m^3 M + (2m - n) = O(m^6)$, interval endpoints in $\{1, \dots, M + 1\} = O(m)$, and threshold $T(G', k') \in \mathbb{Z}_{>0}$ (verified positive even at $k' = n$). Scaling $[l, r] \mapsto [2l, 2r+1]$ also confirms singleton anchors $[k, k]$ are 100% equivalent to positive-length intervals.
- **Lemma 1 (Timestamp / Bucket Equivalence) & Eq. (1):** Airtight across equal endpoints, identical intervals, duplicate processing times, and boundary overlaps $R_i = L_j$. Lexicographic tie-breaking $(t_j, \tilde{p}_j, j)$ matches $\mathbf{1}[t_i < t_j]$ on all pairs with $\tilde{p}_i > \tilde{p}_j$, and $t_{\pi_a} = \max_{s \le a} L_{\pi_s}$ respects $[L_{\pi_a}, R_{\pi_a}]$ and monotonicity.
- **Proposition 2 ($O(N \log N)$ for $\le 3$ distinct $p_j$):** Airtight for $1, 2, 3$ distinct values, empty classes, equal $R'_a = s$, and equal $s = L'_c$.
- **Lemma 2 (Identical-Copy Collapse):** Airtight (`p_a - p_a = 0` eliminates intra-type interactions). *(Non-blocking notation typo on `PROOF.md` L71: writes $\arg\min_{r \in \{1,\dots,c_a\}} g_a(t^{(r)}) \subseteq [L_a, R_a] \cap \mathbb{Z}$ instead of $\arg\min_{t \in \{t^{(1)},\dots,t^{(c_a)}\}} g_a(t)$.)*
- **Lemma 3 (Parabolic Anchor Potential & Strict Interior Exclusion):** All sums, $C_{\mathrm{anc}}$, $U_{p_j}(t)$, endpoint difference $-4 M A_{\mathrm{mult}}(R_j - L_j)\delta_j$, quadratic identity $-t^2 + \lambda L_j^2 + (1-\lambda) R_j^2 = (t-L_j)(R_j-t)$, and $g_j(t) > \min(g_j(L_j), g_j(R_j))$ checked algebraically and with exact `Fraction`.
- **§4 Geometric & Parity Properties (G1)–(G5):** Exhaustively verified. Mod-10 separation keeps port endpoints in $\{1,4,6,9\}$ ($L+R$ odd) and bridge endpoints in $\{2,8\}$ ($L+R$ even); all port–bridge pairs are strictly disjoint, left-interleaving ($Q=q_1(B)$), right-interleaving ($Q=q_2(B)$), or strictly nested (zero quadratic term, linear term exclusively on $z_B$). Simple-graph assumption ensures $k_1 < k_2$ strictly, $\alpha_0(B), \beta_0(B) \ge 7$, $7 \le \mu_0(B) < M$, and $\gamma_B \in 2\mathbb{Z}_{>0}$ (since $4 \mid C_P$).
- **Lemma 4 (Strict Diagonal Dominance & Integer Jacobi Calibration):** Every inequality verified: $\|D^{-1}E\|_\infty < 1/100$, $\|D^{-1}b\|_\infty < K/128$, $\|\delta^*\|_\infty < K/100$, $e_S < 50/99 + 1/200 < 1$, $\|\hat{\delta}\|_\infty < K/50$, $|\rho_a| < 2D_a$, and $\sum_a |\rho_a| < \frac{1}{10} R$. Integer floor-rounding `(2 * num + D_a) // (2 * D_a)` equals $\lfloor \mathrm{num}/D_a + 1/2 \rfloor$ for all signed integers `num`.
- **Theorem 1 Correctness (Steps 5a–5d):** $H_j < A_{\mathrm{mult}} P_{\max}$ forces binary $t_a \in \{L_a, R_a\}$; Eq. (10) holds exactly; $\Phi_{\mathrm{BB}}(z) < \frac{1}{5} R$; $C_P \alpha_B, C_P \beta_B > \gamma_B$; wire and edge penalties each exceed $2R$; independent-set extraction in Step 5c gives $|S| \le \alpha(G') + w + e$ and strict margin $\mathrm{OPT} > T(G', k') + \frac{6}{10} R$ on every NO instance (and $\mathrm{OPT} < T(G', k')$ on every YES instance). Isolated-vertex and trivial edge cases ($k' \le 0$, $m=0$, $k' > n$, $m=1$ with $\mathcal{B}=\emptyset$) are exact.
- **§6 `AMMS C_5` Unweighted `LOP-LP` Gap:** Independently verified exact `Fraction` midpoint feasibility across **all** $17 \cdot 16 \cdot 15 = 4{,}080$ ordered triples $(i, j, k)$, `LP = 1858`, `OPT = 1860`, and `342` order ideals.

## 2. Independent Verification Results (`notes/check-check-9.py` + Stress)
- AST purity of `targets/amms11-1-io-sumcj/notes/check-check-9.py`: `floats/complex=[]`, `ast.Div=[]`.
- `.venv/bin/python -B -W error -u targets/amms11-1-io-sumcj/notes/check-check-9.py` (exit `0`):
  - `test_lemma1_and_prop2`: `60` Lemma 1 (incl. exhaustive bucket & linear-extension checks on singletons/ties/equal endpoints), `100` Prop 2 (`1, 2, 3` distinct lengths), `20` interval-scaling checks.
  - `test_lemma3_parabolic_exact`: `25` random `(M, A_mult, K, L_j, R_j, p_j)` triples with exact `Fraction` concavity verification.
  - `test_trivial_edge_cases`: all Step 0 branches.
  - `test_full_reduction_and_exhaustive_binary`: `10` graphs (`K2, P3, K3, C4, K2+iso, K3+iso, C5, K3,3, K4, Petersen`), exact Eq. (10) identity, full `> 6/10 R` margin check, and exhaustive $2^{N_{\mathrm{var}}}$ global optimality on `K2..C5` (all minimizers satisfy `w = e = 0` and encode max IS).
  - `test_literal_mini_anchor_schedule`: literally expanded `N = 1,602` job instance confirming `sum C_j == C_base + Phi` and all interior points strictly worse.
  - `test_section6_amms_c5_lp_gap`: `LP = 1858 < OPT = 1860`, `342` order ideals, all `4,080` ordered 3-cycle inequalities valid.
- Extra stress test (`K10`, `K_{1,12}`, `K3 ⊔ K3`, `P15`, `W8`): all satisfy `T_thresh > 0`, `max_eps <= 1/156800 << 1/100`, and exact `> 6/10 R` NO margin on `K_{1,12}`, `K3 ⊔ K3`, `W8`.

## 3. `verify.py` Audit & Execution
- AST purity of `targets/amms11-1-io-sumcj/verify.py`: `floats/complex=[]`, `ast.Div=[]` (clean).
- `.venv/bin/python -B -W error -u targets/amms11-1-io-sumcj/verify.py`: exit `0`, all 6 suites `PASS`.
- *(Non-blocking minor notes on `verify.py`: L719 checks `val_is > T_no + 3/10 R` instead of `6/10 R` [L736 checks full `6/10 R`]; L782–788 loops `i < j < k` [680 triples] instead of all 4,080 ordered triples. Both full conditions were independently verified in `check-check-9.py`.)*
