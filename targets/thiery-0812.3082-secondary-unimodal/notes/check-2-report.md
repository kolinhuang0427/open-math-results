# `check-2` Report — `thiery-0812.3082-secondary-unimodal`

**Verdict: `PASS`** (zero blocking defects, zero minor defects).

## 1. Primary Source & Statement Verification

Extracted `tools/.arxiv_cache/eprint/0812.3082.src` (`main.tex` 1,598 lines):

- **Numbering (`main.tex` L34–56, L287–1571):** `\newtheorem{conjecture}[theorem]{Conjecture}` with `[section]`. Section 9 (`\section{Unimodality}`, L1369) contains: Conjecture 9.1 (L1378), Problem 9.2 (L1389), and **Conjecture 9.3** (L1431–1436):
  > Let $G$ be a permutation group, and $(\theta_1,\dots,\theta_m)$ be a system of parameters of $I(G)$. Then, the generating series of the secondary invariants is unimodal, except for $d=0$ and possibly $d=e_t$.
  Exact verbatim match with `TARGET.md` L24–30 and `PROOF.md` L5.
- **Definitions & context (`main.tex` L316–323, L712–783, L864–878, L1375–1377):** Hironaka decomposition & HSOP (L712–726), secondary generating series `\label{eq:degres_secondaires}` (L743–746), elementary symmetric polynomials as a valid HSOP for every permutation group (L766–767), $\mathcal{G}_n$ action on $E(K_n)$ (L316–323), Proposition `\ref{prop.bounds_symmetric}` (L769–783), Figure `\ref{fig.secondaries}`(a) *"System of parameters: symmetric power sums"* (L869), and definition of unimodality (L1375–1377) all match `TARGET.md` and `PROOF.md` verbatim.
- **`CHARTER.md` L15 compliance:** **YES.** Complete, unconditional disproof (**FALSE**) of Conjecture 9.3 via four explicit permutation groups with valid elementary symmetric (equivalently power-sum) HSOPs, including strictly positive $C_3 \times C_3 \le S_6$ and the paper's own graph-invariant group $\mathcal{G}_4 = S_4$ on $E(K_4)$.

## 2. Analytical Verification

- **HSOP & generating series (`PROOF.md` L11–24):** Over a characteristic-$0$ field $\mathbb{K}$, $\mathbb{K}[e_1,\dots,e_m] = \mathbb{K}[p_1,\dots,p_m]$ (Newton's identities); every $x_i$ satisfies $\prod_{j=1}^m (T-x_j) = 0$, so $I(G)$ is finitely generated (and Cohen–Macaulay by Hochster–Eagon) over $\mathbb{K}[e_1,\dots,e_m]$. Molien's formula for permutation matrices $\det(I - z\sigma) = \prod_{c \in \mathrm{cyc}(\sigma)} (1-z^c)$ gives $S_G(z) = \frac{1}{|G|} \sum_{\sigma \in G} \prod_{k=1}^m (1-z^k) / \prod_{c \in \mathrm{cyc}(\sigma)} (1-z^c)$. Any $1 \le a < b < c \le e_t - 1$ with $s_a > s_b < s_c$ unconditionally refutes unimodality on $[1, e_t-1]$. **Exact.**
- **Explicit polynomial & anti-invariant checks (`PROOF.md` L32–62):**
  - $V_4 \le S_4$: hand-checked expansion $\frac{1}{4}[(1+3z+5z^2+6z^3+5z^4+3z^5+z^6)+(3-3z+3z^2-6z^3+3z^4-3z^5+3z^6)] = 1 + 0z + 2z^2 + 0z^3 + 2z^4 + 0z^5 + z^6$ (`s_2=2 > s_3=0 < s_4=2`). **Exact.**
  - $C_6 \le S_6$: $\mathrm{sgn}(123456) = -1$ and $x_1-x_2+x_3-x_4+x_5-x_6$ is a degree-$1$ anti-invariant, so $\mu = 1, e_t = 14$ (`s_6=17 > s_7=16 < s_8=17`, strictly positive on $[2, 14]$). **Exact.**
  - $C_3 \times C_3 \le S_6$: all elements even ($\mu=0, e_t=15$, palindromic), strictly positive on all $0 \le d \le 15$ (`s_6=10 > s_7=9 < s_9=10`). **Exact.**
  - $\mathcal{G}_4 = S_4$ on $E(K_4)$: cycle-type counts $1\times(1^6)$, $6\times(1^2,2^2)$ (transpositions) $+ 3\times(1^2,2^2)$ (double transpositions) $= 9\times(1^2,2^2)$, $8\times(3^2)$, $6\times(2,4)$; all even ($\mu_4 = 0, e_t = 15$, palindromic; `s_6=4 > s_7=3 < s_9=4`). **Exact.**

## 3. Independent Zero-Float Verification & Author Script

- **Independent script:** `/Users/kolin/.gemini/antigravity/brain/ee5b971c-dce2-45ce-b284-81c6dd79bd07/scratch/check2_thiery0812.py` (written purely from `main.tex` and `PROOF.md`, before reading `verify.py`). Generates all four groups from permutations, verifies orders, cycle-type histograms, $t = m!/|G|$, palindromicity when all permutations are even, computes $S_G(z)$ by **both** exact power-series Molien's theorem (verifying zero coefficients for $e_t+1..e_t+4$) **and** direct $G$-orbit monomial enumeration across all degrees $0 \le d \le e_t$ (no Molien), and verifies the strict dips inside $[1, e_t-1]$ (plus all $s_d \ge 1$ for $C_3 \times C_3$).
- **Run command:** `.venv/bin/python -B -W error -u` on both scripts — **both exit code `0`**:
  ```text
  [PASS] V_4 <= S_4: |G|=4, t=6, e_t=6, Molien==Orbit, s_2=2>s_3=0<s_4=2
  [PASS] C_6 <= S_6: |G|=6, t=120, e_t=14, Molien==Orbit, s_6=17>s_7=16<s_8=17
  [PASS] C_3 x C_3 <= S_6: |G|=9, t=80, e_t=15, Molien==Orbit, s_6=10>s_7=9<s_9=10
  [PASS] G_4 = S_4 on E(K_4): |G|=24, t=30, e_t=15, Molien==Orbit, s_6=4>s_7=3<s_9=4
  ALL INDEPENDENT CHECK-2 SUITES PASSED
  === AUTHOR VERIFY ===
  PASS V4<=S4: m=4, |G|=4, t=6, e_t=6, dip s[2]=2 > s[3]=0 < s[4]=2
  PASS C6<=S6: m=6, |G|=6, t=120, e_t=14, dip s[6]=17 > s[7]=16 < s[8]=17
  PASS C3xC3<=S6: m=6, |G|=9, t=80, e_t=15, dip s[6]=10 > s[7]=9 < s[9]=10
  PASS G4(S4 on E(K4))<=S6: m=6, |G|=24, t=30, e_t=15, dip s[6]=4 > s[7]=3 < s[9]=4
  Suite 5 PASS: AST clean (zero float/complex/Div/Pow/pow).
  ALL 5 SUITES PASSED
  ```
- **External AST audit** (checking for `float` constants/calls, `ast.Div`, `ast.Pow`, `pow`, and `math`/`random`/`numpy`/`scipy`/`decimal`/`fractions`/`cmath`/`statistics` imports):
  ```text
  check2_thiery0812.py: bad=[]
  verify.py: bad=[]
  ```
