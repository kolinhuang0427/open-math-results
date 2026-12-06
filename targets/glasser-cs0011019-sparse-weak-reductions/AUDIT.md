# Adversarial Audit Report: `targets/glasser-cs0011019-sparse-weak-reductions`

- **Auditor:** `audit-43` (strictly blind, adversarial Pro audit)
- **Target:** Christian Glaßer & Lane A. Hemaspaandra, *"A Moment of Perfect Clarity II: Consequences of Sparse Sets Hard for NP with Respect to Weak Reductions"*, `arXiv:cs/0011019v1` (*ACM SIGACT News* 31(4), 2000)
- **Files Inspected:** `TARGET.md`, `PROOF.md`, `verify.py` (plus primary published literature including Buhrman–Fortnow–Hitchcock–Loff *MFCS* 2013 and Buhrman–Hemaspaandra–Longpré *SICOMP* 1995; zero files in `notes/` were opened)
- **Pass-1 Verdict:** `FAIL` (4 concrete fixable blocking defects + 5 minor expository notes)
- **Pass-2 Verdict:** **PASS** (all 4 blocking issues and all 5 minor notes verified completely resolved with zero newly introduced defects; `verify.py` passes cleanly with `-W error`, 0 floats, 0 `ast.Div`, pure stdlib)

---

## 1. Pass-2 Verification of Blocking Fixes

### Blocking Issue 1 (Theorem 2(a) degree for $k$-anti-Horn & $k$-Horn) — **RESOLVED**
- **Pass-1 defect:** Stated $D = k$ for $k$-anti-Horn and $k$-Horn, refuted by $1$-anti-Horn $\mathrm{XNOR}(x,y) = (\overline{x}\vee y)\wedge(\overline{y}\vee x)$ which has PTF degree $2 = k + 1 > 1$.
- **Pass-2 verification (`PROOF.md` lines 200, 209–214):** Explicitly states $D = k$ for $k$-CNF (`c(k-btt)`) and $k$-DNF (`d(k-btt)`), and $D = k + 1$ for $k$-anti-Horn ($\mathrm{R}^p_{k\text{-ah}}(S) \subseteq \mathrm{R}^p_{(k+1)\text{-CNF}}(S)$) and $k$-Horn ($\mathrm{R}^p_{k\text{-Horn}}(S) \subseteq \mathrm{R}^p_{(k+1)\text{-CNF}}(S)$), matching the general $a + b \le D$ violation-indicator proof. Completely airtight.

### Blocking Issue 2 (Theorem 4(1) non-monotone $f(n)$ query bound & $f(m)=0$ edge case) — **RESOLVED**
- **Pass-1 defect:** Used $f(n)$ queries on length $|z| = m_n > n$ without assuming monotonicity of $f$, violating $A \le^p_{f(|z|)\text{-}ctt} T$ when $f(n) > f(m_n)$, and queried $\{0\}$ on lengths where $f(|z|) = 0$.
- **Pass-2 verification (`PROOF.md` §6.1, part 2 lines 113–120, 126–166):**
  - Defines $f'(n) := \min(f(m_n), \lfloor n^{1/2} \rfloor)$. Since $f(N) = \omega(1)$ and $m_n \to \infty$, we have $f'(n) = \omega(1)$, $f'(n) \le n^{1/2} \le n$, and $f'(n) \le f(m_n) = f(|z|)$ unconditionally without any monotonicity assumption on $f$.
  - Defines the finite set $Z_0 := \{z \in \Sigma^* : f(|z|) = 0\}$, notes $\mathrm{WF} \cap Z_0 = \emptyset$ (since $z \in \mathrm{WF}$ requires $f'(n) \ge 1 \implies f(m_n) \ge 1$), sets $A := Z_0 \cup \text{block-YES}$ and $A_{\mathrm{dtt}} := \{z \in \mathrm{WF} : z \notin A\}$.
  - Verified all three cases of both $A \le^p_{f(|z|)\text{-}ctt} T$ and $A_{\mathrm{dtt}} \le^p_{f(|z|)\text{-}dtt} T'$ (empty query set $\emptyset$ on $Z_0$ accepted by `0-ctt` and rejected by `0-dtt`; single query $\{0\}$ with $0 \notin T, T'$ on malformed inputs with $f(|z|) \ge 1$; $f'(n) \le f(|z|)$ queries on $\mathrm{WF}$).
  - Verified $A = (\overline{A_{\mathrm{dtt}}} \cap \mathrm{WF}) \cup Z_0$ identically and all references in the Greedy Sunflower Core Extraction updated consistently to $f_* := f'(n)$. Completely airtight.

### Blocking Issue 3 (Theorem 1 Step 3 non-tally query count + monotonicity of polynomial bounds) — **RESOLVED**
- **Pass-1 defect:** Step 3 deduced $|Q(x)| \le m(n) + 1$ from $\max_{y \in Q(x)} |y| \le m(n)$, which fails if $Q(x)$ includes non-tally strings outside $\{0\}^*$.
- **Pass-2 verification (`PROOF.md` lines 75, 100, 124, 163–175, 181, 185):**
  - Step 3 now chooses strictly increasing $m(n) \ge n + 1$ bounding **both** $\max_{y \in Q(x)} |y| \le m(n)$ and $|Q(x)| \le m(n)$ (valid since $x \mapsto Q(x)$ runs in polynomial time), and explicitly notes that non-tally strings contribute $0$ to $|Q(x) \cap T|$ while being counted in $|Q(x)| < m(n) + 1 < 2^{B(n)}$, preserving $\|w_{N(n)}\|_1 \le 4 N(n)$.
  - Steps 2 and 4 and Section 2 explicitly specify $p_S, m, W, r, W_{\mathrm{gate}}$ as non-decreasing polynomials, making $\mathrm{off}(n) \le n B(n)$ and $|W_{n, j}| \le M_n = 2 W_{\mathrm{gate}}(r(n)) + 3$ hold literally. Completely airtight.

### Blocking Issue 4 (Theorem 3(4) definition & closure of $\mathrm{PH} \subseteq \mathrm{P}/\alpha$) — **RESOLVED**
- **Pass-1 defect:** $\mathrm{P}/\alpha$ was undefined in Section 2 and $A \in \mathrm{P}/\alpha \implies \mathrm{PH} \subseteq \mathrm{P}/\alpha$ failed under strict fixed-length Karp–Lipton $\mathrm{P}/\alpha$.
- **Pass-2 verification (`PROOF.md` lines 78, 257, part 2 line 94):**
  - Section 2 explicitly defines $\mathrm{P}/\alpha$ (matching Buhrman–Fortnow–Hitchcock–Loff 2013, Theorem 4) as deterministic polynomial-time access to $\alpha(m)$ at polynomial lengths $m \le \mathrm{poly}(|x|)$ ($\mathrm{P}^\alpha$), noting equivalence with strict fixed-length Karp–Lipton $\mathrm{P}/\alpha_B$ for padded $\alpha_B(n) := \alpha(p_B(n))$ with $G_{\alpha_B} \in \mathrm{coNP}$.
  - Proof of Part (4) uses a paddable $\mathrm{P}^{\mathrm{NP}}$-complete (hence $\mathrm{PH}$-complete) language $A$ and explicitly constructs the length-uniform reduction $|g_B(x)| = p_B(|x|)$ for any $B \in \mathrm{PH}$, querying $\alpha(p_B(|x|))$. Completely airtight.

### All 5 Minor Notes — **RESOLVED**
1. **Section 5.1 ($L_{\mathrm{GL}}$):** Linear constraints $(\mathbf{U}, \mathbf{c})$ are now folded directly into $L_{\mathrm{GL}}$ from the start (lines 261–265 & part 2 lines 1–45), giving exact instance size $O(|\phi| + n^2)$ and exact assignment domain $\{0, 1\}^n$ with zero auxiliary variables.
2. **Theorem 2(b) (line 217):** Explicitly clamps $|t_0| > W$ to constant $1 \in \mathcal{Z}_0(S)$ when encoding $P(\chi_S) = t_0$ via $(P(\chi_S) - t_0)^2 = 0 \in \mathcal{Z}_{2k}(S)$ with $L_1$-weight $\le 4W^2$.
3. **Theorem 2(e) (lines 204, 242–244):** Uses $L \le c \log_2(n + 2)$ and $L_1$-weight $\le 1 + 2 \cdot 3^k (n + 2)^c$, handling $n \in \{0, 1\}$ cleanly.
4. **Theorem 3(3) (part 2 lines 63, 67, 70, 76, 79):** Explicitly includes malformed length-$n$ strings in block $0$ with true label $-1$ (and notes direct $\mathrm{P}$-filtering before querying $H_{v^{(K)}}$).
5. **Theorem 5 & `verify.py` Test 6 (part 2 lines 182, 193, 210; `verify.py` line 984):** Explicitly specifies $\mathrm{rhs}(\gamma) \subseteq \Sigma^{\le q(n)}$ in Theorem 5 and adds $k = 1$ cases `(2, 1), (3, 1)` to `verify.py` Test 6.

---

## 2. Full Audit Summary Across All Five Theorems

1. **Theorem 1 ($\mathrm{R}^p_{\mathrm{PTF}(k, \mathrm{poly})}(\mathrm{SPARSE}) = \mathrm{R}^p_{maj}(\mathrm{SPARSE}) = \mathrm{R}^p_{maj}(\mathrm{TALLY}) = \mathrm{P}_m(\widehat{\mathrm{LT}}_1)$):** **PASS.** Signed Prime-Field Reed–Solomon embedding (Step 2) verified across all edge cases (empty $S$, empty PTF, duplicate tuples, repeated variables, clamping, $n = 0$, index disjointness, noise $< (p_n-1)/4$, exact margins, even query counts with zero ties for both strict and weak majority). Steps 1, 3 (patched, $\|w_N\|_1 \le 4N$), and 4 (sliding-window normalization, zero ties) all verified.
2. **Theorem 2 (Broad truth-table formula classes inside $\mathrm{R}^p_{\mathrm{PTF}(O(1), \mathrm{poly})}(\mathrm{SPARSE})$):** **PASS.** Parts (a) (patched: $D = k$ for $k$-CNF/$k$-DNF, $D = k + 1$ for $k$-anti-Horn/$k$-Horn), (b) (Zhegalkin Odd-Integer Parity Product $G_\beta$, checked algebraically + exhaustively for $r \le 3$ + independently at $r = 4$), (c) ($r$-$\oplus$ of PTFs), (d) ($c$-intervals & bounded-alternation symmetric predicates), (e) ($O(\log n)$ decision lists of $k$-btt), and (f) (`maj(btt)`) all verified.
3. **Theorem 3 (Sharpened collapses from $\mathrm{SAT} \le^p_m \widehat{\mathrm{LT}}_1$):** **PASS.**
   - **Part (1) ($\mathrm{NP} = \mathrm{RP}$):** Uniform `RP` machine evaluates $f_j(\mathcal{I}_k, r)$ deterministically via the fixed polynomial-time reduction $f$ without ever needing $w, \theta, S, j^*$ (zero non-uniformity leak); Lemma 3.1 ($\ell_1$-$\ell_\infty$ Walsh–Fourier correlation), Lemma 3.2 (self-contained Kushilevitz–Mansour with deterministic abort bound $|B_t| \le 4/\tau^2$ and fresh samples making the adaptive union bound rigorous), and Lemma 3.3 (pairwise-independent affine Valiant–Vazirani $\ge 3/16$, exact zero false positives, 8-trial amplification $> 0.70 > 1/2$) all verified analytically and by independent randomized-sampling simulation.
   - **Part (3) ($\mathrm{NP}^{\mathrm{SAT}^{=n}} \subseteq \mathrm{P}^{\mathrm{SAT}[\varepsilon n]} \cap \mathrm{NP}/\varepsilon n$):** Lemma 3.4 integer Perceptron Novikoff bound $13(N+1)W^2$, carried-$v$ block self-reduction, maximality induction, downward closure for binary search, and query/advice count $\le \varepsilon n$ all verified.
   - **Part (2) ($\mathrm{PH} = \mathrm{P}^{\mathrm{NP}} = \mathrm{P}^{\mathrm{RP}} = \mathrm{BPP}$) & Part (4) ($\mathrm{PH} \subseteq \mathrm{P}/\alpha$ with $G_\alpha \in \mathrm{coNP}$, $\mathrm{E}^{\mathrm{NP}} \not\subseteq \mathrm{SIZE}(2^{\varepsilon_0 n})$):** Both verified after Pass-2 patch.
4. **Theorem 4 (Unconditional two-sided separations):** **PASS.** Greedy Sunflower Core Extraction + Kolmogorov complexity (patched with $f'(n) = \min(f(m_n), \lfloor n^{1/2} \rfloor)$ and explicit $Z_0$ handling) and Parseval parity obstruction $\mathrm{R}^p_{\oplus tt}(\mathrm{TALLY}) \not\subseteq \mathrm{P}_m(\widehat{\mathrm{LT}}_1)$ both verified.
5. **Theorem 5 (Sharp `Claim A2` threshold $s^k + 1$ & matching $K_{s,\dots,s}^{(k)}$):** **PASS.** Upper bound, `packalgo` loop tightening $(s^{k+1}+1)^k \to (s^k+2)^k$, and adversarial lower bound (including $k = 1$) all verified.
6. **Mechanical & Primary-Source Audit:**
   - `.venv/bin/python -W error -u targets/glasser-cs0011019-sparse-weak-reductions/verify.py`: **EXIT 0**, all 6 suites pass (`144 + 256 + 100` Thm 1 checks; `16,656` Zhegalkin + end-to-end + `680` DL checks; Perceptron + DFS block-maximality; exact Walsh–Fourier + KM + VV; Sunflower + Parseval; Claim A2 ceiling recurrence + 8 lower-bound pairs incl. $k=1$ + 21 exhaustive + 600 stress tests).
   - AST check: `ast.Div = []`, float constants `= []`, `float` references `= []`, strictly pure stdlib (`fractions.Fraction`, `itertools`, `math`, `random`).
   - Primary-source citations (`cs/0011019v1`, BFHL 2013, BHL 1995, VV 1986, GL/KM, Kannan 1982) and Scope Honesty (§1.3) are accurate and faithful.
