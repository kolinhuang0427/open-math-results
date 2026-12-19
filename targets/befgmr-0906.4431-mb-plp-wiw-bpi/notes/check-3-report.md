# Independent Verification Report (`check-3`)

- **Target:** `targets/befgmr-0906.4431-mb-plp-wiw-bpi/`
- **Source:** Binkele-Raible, Erdélyi, Fernau, Goldsmith, Mattei, and Rothe, *"The Complexity of Probabilistic Lobbying"*, `arXiv:0906.4431v4` (`main-nc.tex`, 4,212 lines; *ADT 2009* LNCS **5783** / *Discrete Optimization* **11**:1–21, 2014)
- **Verifier:** `check-3` (independent statement & zero-float mechanical audit)
- **Verdict:** **`PASS`** (0 blocking defects; 3 minor citation/runtime-precision notes below)

---

## 1. Exact Primary-Source & Scope Check (`CHARTER.md` L15)

Directly inspected `tools/.arxiv_cache/eprint/0906.4431.src` (`main-nc.tex`):

- **Table 2 (`tab:plpiw`, L2274–2277):** Both `MB-SM-PLP-WIW` (L2274) and `MB-AM-PLP-WIW` (L2276) list `?` in column 4 (`Budget per Issue`), citing `\ref{thm:plpiw-11-12-21-22-is-np-hard}, \ref{thm-issueweighted-FPT}`.
- **Conclusions (L4170–4183):** Verbatim match — *"The parameterized complexity of the problems involving microbribery with issue weighting, under either strict majority or average majority, parameterized by the budget per issue, is an open issue as well (again, see Table~\ref{tab:plpiw}). In fact, we did not see how to put these problems in any level of the W-hierarchy."*
- **Unambiguity of "budget per issue":** Every occurrence in `main-nc.tex` (L1377–1379, L2491, L2628–2629, L2664, L2712–2714, L2868, L2879, L2905) defines "budget per issue" as $\nicefrac{B}{n}$ (using $\lfloor B/n \rfloor$ or $\lceil B/n \rceil$ interchangeably). Under all three conventions $\kappa \in \{B/n, \lfloor B/n \rfloor, \lceil B/n \rceil\}$, $B \le (\kappa + 1) n$ holds for all $n \ge 1, B \in \mathbb{N}$.
- **Problem definitions & cost semantics:**
  - L648–737: $k \in \mathbb{N}$ (denominator $k+1$), $c_{i,j}[\ell] = \text{--}$ for $\ell < \ell_0(i,j)$, $c_{i,j}[\ell] = 0 \iff \ell = \ell_0(i,j)$ (L722–723), monotone nondecreasing for $\ell \ge \ell_0(i,j)$ (L689–691), integer budget $B$ (L712), WLOG target $\vec{Z} = 1^n$ (L725–737).
  - L876–889: Microbribery update rule sets $c_{i,j}[\ell] := \text{--}$ if $c_{i,j}[\ell] = \text{--}$ or $c_{i,j}[\ell] - d \le 0$, else $c_{i,j}[\ell] - d$; sets $T = \operatorname{argmax}\{\ell \mid c_{i,j}[\ell] = \text{--}\}$, $c_{i,j}[T] := 0$, $p'_{i,j} = T/(k+1)$. Sequential donations $d_1, d_2 \in \mathbb{N}$ to $(i,j)$ are identically equivalent to a single donation $d_1 + d_2$.
  - L1047–1068: Strict majority (`SM`) requires $|\{i : p'_{i,j} > t\}| > m/2$; average majority (`AM`) requires $\frac{1}{m}\sum_i p'_{i,j} > t$ (both strict `>`).
  - L1260–1281: `MB-Y-PLP-WIW` given $(P, C_P, \vec{W} \in \mathbb{N}_{>0}^n, O \in \mathbb{N}_{>0}, B \in \mathbb{N}, t \in \mathbb{Q}_{[0,1[})$, target $1^n$.
- **`thm-issueweighted-FPT` (L3094–3143):** States `MB-SM-PLP-WIW` and `MB-AM-PLP-WIW` parameterized by budget or objective are in `FPT`, and L3133–3136 writes the `Knapsack` DP runtime as $O(n 2^{|B|})$ (which equals $O(n B)$) without substituting $B \le (\kappa + 1) n$ for the budget-per-issue parameter. `PROOF.md` L30 transparently discloses this!

---

## 2. Line-by-Line Audit of `PROOF.md` (L1–72)

- **Step 0 (L18–30):** Sound. `n = 0` or `m = 0` → NO; `B <= (\kappa + 1) n` holds for all three conventions (and $B = 0 \implies \kappa = 0 \implies B \le n$).
- **Step 1 (L32–55):** Sound.
  - Decoupling across issues is exact because sequential donations sum on each `(i,j)` independently.
  - `SM` Case 1 (L42–46): exact, handles $t = 0$, plateau costs, and `--` entries (since $\ell < \ell_0$ with $\ell > t(k+1)$ implies $\ell_0 > t(k+1)$ with $c_{i,j}[\ell_0] = 0$).
  - `AM` Case 2 (L48–55): exact, $D_{i,j}$ reduction is lossless (incl. plateau costs and $B = 0$ where $D_{i,j} = \{0\}$), $|D_{i,j}| \le k+2$, DP recurrence $F_j[i][d]$ and threshold check $F_j[m][d] \cdot b_t > m(k+1) a_t$ are exact.
- **Step 2 (L57–70):** Sound. Standard `0/1 Knapsack` DP over $d \in \{0, \dots, B\}$ stores sums in $\{0, \dots, \sum w_r\}$ of bit-length $\le |I|$ even with binary-encoded $w_j$ and $O$. With $B \le (\kappa + 1) n$, Step 2 runs in $O((\kappa + 1) n^2 |I|)$ bit operations, giving deterministic $\mathsf{FPT}$ (linear in $\kappa$).
- **NP-hardness remark (L72):** Confirmed in `main-nc.tex` L2378–2406: the `Knapsack` reduction sets $m = 1, k = 0, c_{1,j}(1) = w(o_j), w_j = p(o_j), B = W, O = P, t = 1/2$, so $B/n = W/n$ is exponential in $|I|$ for binary $W$.

### Minor Non-Blocking Notes (for optional cleanup)
1. **Theorem / section numbering in `arXiv:0906.4431v4` (`main-nc.tex` uses `\newtheorem{theorem}{Theorem}[section]` with shared counter):**
   - `PROOF.md` L30 cites `Theorem 4.6 / thm-issueweighted-FPT` → in `0906.4431v4` it is **Theorem 5.6** (L3094, Section 5 `Parameterized Complexity Results`).
   - `PROOF.md` L72 cites `Theorem 3.1 / thm:plpiw-11-12-21-22-is-np-hard` → in `0906.4431v4` it is **Theorem 4.6** (L2346, Section 4 `Classical Complexity Results`).
   - `TARGET.md` L2 cites `Section 6 'Conclusions'` → in `0906.4431v4` `Conclusions` is **Section 7** (L4116; Section 6 is `Approximability`, L3443).
2. **Runtime-bound precision (`PROOF.md` L7–8, L46, L55):**
   - L8 writes $O((\kappa+1) n^2 (|I| + m(k+2)))$, omitting the $\log(m(k+2))$ factor present in L55.
   - Under strict bit-complexity (rather than word-RAM unit comparisons on $|I|$-bit integers): `SM` scanning/sorting costs $O(nm(k+2)|I| + nm\log m \cdot |I|)$, and `AM` checking $x \le d$ and comparing $F_j[m][d] \cdot b_t > m(k+1) a_t$ adds $O(|I|)$ / $O(|I|^2)$ bit factors (noting also $nm(k+2) \le |I|$ tightens Step 1's table-transition count to $O((\kappa+1) n |I|)$). None of this affects correctness or $\mathsf{FPT}$ membership.
3. **Minor `PROOF.md` L34 / L44 nuance:** `c_{i,j}[\ell] = \text{--}` entries never exceed $\ell_0(i,j)$, where $c_{i,j}[\ell_0] = 0$ already ensures $p_{i,j}^{\mathrm{num}}(d) \ge \ell_0$ for all $d \ge 0$; verified exact.

---

## 3. Author `verify.py` Audit & Raw Output

- File: `targets/befgmr-0906.4431-mb-plp-wiw-bpi/verify.py` (530 lines).
- External AST / token audit: `AST_BAD= [] DIV= [] FLOAT_LIT= []` (completely clean).
- Command: `.venv/bin/python -B -W error -u targets/befgmr-0906.4431-mb-plp-wiw-bpi/verify.py` (exit `0`):
  ```
  [Suite 1] MB-SM-PLP-WIW exhaustive BF vs FPT DP
    PASS SM/n0_boundary: ans=False
    PASS SM/m0_boundary: ans=False
    PASS SM/B_lt_n_kappa0_partial_win: ans=True
    PASS SM/B_eq_n_even_m2: ans=False
    PASS SM/m3_multi_step_t_1_2: ans=True
    PASS SM/m3_multi_step_tight_B2: ans=False
    PASS SM/m2_n3_t_2_5_knapsack: ans=False
    PASS SM/m2_n3_large_binary_weights: ans=False
    PASS SM/m2_n2_exact_tie_fails_strict: ans=False
    PASS SM/m2_n2_unwinnable_issue_ignored: ans=True
    PASS SM/m1_n3_knapsack_exact: ans=True
    PASS SM/m1_n3_knapsack_impossible: ans=False
    PASS SM/m4_n2_even_SM_needs_3_voters: ans=False
    PASS SM/m3_n2_t_2_3_flat_plateau_cost: ans=False
  [Suite 2] MB-AM-PLP-WIW exhaustive BF vs FPT DP
    PASS AM/n0_boundary: ans=False
    PASS AM/m0_boundary: ans=False
    PASS AM/B_lt_n_kappa0_partial_win: ans=True
    PASS AM/B_eq_n_even_m2: ans=True
    PASS AM/m3_multi_step_t_1_2: ans=False
    PASS AM/m3_multi_step_tight_B2: ans=False
    PASS AM/m2_n3_t_2_5_knapsack: ans=True
    PASS AM/m2_n3_large_binary_weights: ans=False
    PASS AM/m2_n2_exact_tie_fails_strict: ans=False
    PASS AM/m2_n2_unwinnable_issue_ignored: ans=True
    PASS AM/m1_n3_knapsack_exact: ans=True
    PASS AM/m1_n3_knapsack_impossible: ans=False
    PASS AM/m4_n2_even_SM_needs_3_voters: ans=False
    PASS AM/m3_n2_t_2_3_flat_plateau_cost: ans=False
  [Suite 3] PASS raw ALL-integer payment enumeration (18 configs x 256 tuples)
  [Suite 4] PASS bounds, strict-> tampers, and n=12,m=6,k=5,B=36 witness reconstruction
  ALL VERIFICATION SUITES PASSED (ZERO FLOATS)
  ```

---

## 4. Independent Zero-Float Verification Script

Written from scratch without copying author code at `/Users/kolin/.gemini/antigravity/brain/e3ade34c-fde4-4fce-b86e-889f0bdd1685/scratch/check3_b0906_bpi_verify.py` (uses `Fraction` + literal L881–889 matrix-mutation update, 1D backward Knapsack DP, unfiltered raw integer enumeration, 200×2 random fuzz instances, and $w_j \approx 2^{120}$).

Command: `.venv/bin/python -B -W error -u /Users/kolin/.gemini/antigravity/brain/e3ade34c-fde4-4fce-b86e-889f0bdd1685/scratch/check3_b0906_bpi_verify.py` (exit `0`):
```
[OK] Self AST check: zero floats/complex/Div/pow
[OK] Sequential L881-889 donation additivity verified (100 random rows)
[OK] B <= (kappa+1)*n verified for all 3 conventions (n=1..30, B=0..150)
[OK] 14 edge/stress configs matched UNFILTERED raw integer brute force
[OK] 200x2 random fuzz instances matched (YES counts: {'SM': 133, 'AM': 146})
[OK] Larger binary-weight instance (m=5,n=10,k=4,B=25,w~2^120) verified
ALL INDEPENDENT CHECKS PASSED (ZERO FLOATS)
```
