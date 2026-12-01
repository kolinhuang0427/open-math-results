# Gate 3 Independent Adversarial Audit — `targets/jiraskova-0907.5072-dfa-positional-addition/`

- **Auditor:** `audit-1` (`Gemini Pro Next`; blind mathematical & symbolic audit completed before reading `notes/check-check-1.md` and `notes/indep_check_check-1.py`)
- **Target:** `targets/jiraskova-0907.5072-dfa-positional-addition/` (Jirásková & Okhotin, *DCFS 2009* `arXiv:0907.5072v1` `e16_jiraskova.tex` `L1192–1202` / *JALC* 15(1/2):121–133, 2010 — asymptotic deterministic state complexity of base-$k$ positional addition $\boxplus^R$)
- **Verdict:** **PASS** (zero blocking defects across both Theorem 1 and Theorem 2; minor non-blocking citation/exposition nits and standard scope/VoR disclosures logged in Section 5).

---

## 1. Primary-Source Statement & Definition Fidelity

Verified verbatim against `e16_jiraskova.tex` unpacked directly from `tools/.arxiv_cache/eprint/0907.5072.src`:

- **Open problem quote (`e16_jiraskova.tex` `L1192–1202`):** Matches `TARGET.md` `L16` word-for-word.
- **Definitions verified (`L146–195`, `L272–287`, `L311–323`, `L349–485`):**
  - Alphabet $\Sigma_k = \{\mathtt{0}, \dots, k-1\}$ ($k \ge 2$), positional value $(a_{\ell-1}\cdots a_0)_k = \sum_{i=0}^{\ell-1} a_i k^i$, LSB-first addition $K \boxplus^R L = (K^R \boxplus L^R)^R$ (`\plus` macro at `L30`), complete DFAs ($|\delta(q, a)| = 1$) vs. partial DFAs ($|\delta(q, a)| \le 1$).
  - Proper no-leading-zero convention for LSB-first notation requires no *trailing* zero ($K, L \subseteq \Sigma_k^* \setminus \Sigma_k^* \mathtt{0}$; note `e16_jiraskova.tex` `L323, L354` has a known source typo writing $\mathtt{0}\Sigma_k^*$). Both Theorem 1 and Theorem 2 witnesses strictly satisfy $L \subseteq \Sigma_k^+ \setminus \Sigma_k^* \mathtt{0}$ ($\varepsilon \notin L$ and no transition on digit `0` enters any accepting state).
  - Lemma 1 Sum NFA $C = (Q^{AB} \cup Q^A \cup Q^B \cup \{q_{\mathrm{acc}}\}, \Sigma_k, \delta, q_0, F)$ (`L349–485`) matches `PROOF.md` `L52` and all transition/acceptance rules used in Parts I & II.

---

## 2. Adversarial Line-by-Line Mathematical Audit (`PROOF.md` `L1–128`)

### Part I — Theorem 1 ($k \ge 200$, `L22–88`)
1. **Witness DFAs $A_m, B_n$ (`L24–48`):** For all $k \ge 200$ and $m, n \ge 2$, $D_A$ has 10 distinct digits in $[0, 130] \subset \Sigma_k$ and $D_B$ has 12 distinct digits in $[0, 47] \cup [k-99, k-41] \subset \Sigma_k$ ($k - 99 \ge 101 > 47$). Since $0 \neq 1$ and Role `0` ($\mathsf{no1}$) maps $1 \mapsto \bot$ and $i \mapsto i$ ($i \neq 1$), no transition on `0` enters accepting state `1`, so $L(A_m), L(B_n) \subseteq \Sigma_k^+ \setminus \Sigma_k^* \mathtt{0}$. Adding 1 non-accepting dead sink state produces complete DFAs $\widetilde{A}_{m+1}, \widetilde{B}_{n+1}$ recognizing the identical languages. **PASS.**
2. **Lemma 1 (`L54–71`):** Independently checked both algebraically across all four regimes and via an independent symbolic Python verification over all $10 \times 12 \times 2 = 240$ triples $(a, b, c)$ parametrically for **all** $k \ge 200$: carry $c'$ is $k$-independent on every triple, target set $T = \{22, 18, 16, 2, 60, 12, 95\}$ hits exclusively the listed transitions, and $12, 95 \notin (D_A \cup (D_A+1) \cup D_B \cup (D_B+1)) \pmod k$. **PASS.**
3. **Reachability, Partial-DFA Liveness, & Isolation (`L73–88`):**
   - Stage 1 ($w_0 = 22 \cdot 18$), Stage 2 ($16$-insertion loop across $j = 0..n-1, i = 0..m-1$, verified valid even for $m = 2$ or $n = 2$ with $2 \bmod r$), Stage 3 ($60$-copy of $S_1$), and Stage 4 ($2$-deletion of $(P \times Q) \setminus S_0$) yield $\delta(q_0, x_{(S_0, S_1)}) \cap Q^{AB} = (S_0 \times \{0\}) \cup (S_1 \times \{1\})$.
   - **Stage 4 `(1, 1)`-last partial-DFA liveness (`L79–81`):** When $(S_0, S_1) = (\emptyset, \emptyset)$, processing $(1, 1)$ last ($d_1 = 0$) makes $x_{(\emptyset, \emptyset)}$ end directly on digit `2` from $(1, 1, 0)$, entering $(A, 1, 0), (B, 1, 0) \in F$ (under Lemma 1 (II)–(III), via $a = 2$ with $B$ finished and $b = 2$ with $A$ finished). Thus $x_{(\emptyset, \emptyset)} \in L(A_m) \boxplus^R L(B_n)$ is live (cannot be undefined $\bot$ in a partial DFA) while still rejecting every $y_{(p, q, c)}$.
   - Suffixes $y_{(p, q, c)} = 22^{(1-p)\bmod m} 18^{(1-q)\bmod n} d_{\mathrm{acc}, c}$ kill $q_{\mathrm{acc}}$ immediately, keep $Q^A \cup Q^B$ inside $Q^A \cup Q^B$ on $22, 18 \neq 1$ and kill it on $d_{\mathrm{acc}, c} \in \{12, 95\}$ (which also prevents $Q^{AB} \to Q^A \cup Q^B \cup \{q_{\mathrm{acc}}\}$ on the final digit), and uniquely accept $(p, q, c) \in Q^{AB}$.
   - Yielding $g_k^{\mathrm{part}}(m, n) \ge 2^{2mn}$, $g_k(M, N) \ge 2^{2(M-1)(N-1)}$, and $\log_2 g_k(M, N) = 2MN + O(M+N) = (2 + o(1))MN$ for every $k \ge 200$. **PASS.**

### Part II — Theorem 2 (All Fixed Bases $k \ge 2$, `L92–128`)
1. **Modified Base-$K$ Digit Table (`L94–105`):** For $k \in \{2, \dots, 199\}$ and minimal $L \ge 2$ with $K = k^L \ge 650$, $K - 440 \ge 210$ and $\alpha_1 > \alpha_0 = K - 220 > K/2 \ge K/k = k^{L-1}$ (guaranteeing a nonzero $L$-th base-$k$ digit for role `5`). Independently verified symbolically across all 9 block regimes of $D_A^* \times D_B^* \times \{0, 1\}$ for **all** integers $K \ge 650$: carry $c'$ is $K$-independent on every triple, target set $T^* = \{22, 18, 16, 2, 60, K-440, K-419\}$ hits exclusively the intended roles (with zero role-`5` hits on $\{22, 18, 16, 2, 60\}$, and unique `(5, 5)` hits on $K-440$ at $c=0, c'=1$ and $K-419$ at $c=1, c'=1$), and $d_{\mathrm{acc},0}^*, d_{\mathrm{acc},1}^* \notin D_A^* \cup (D_A^*+1) \cup D_B^* \cup (D_B^*+1) \pmod K$. **PASS.**
2. **Base-$k$ Prefix-Trie DFAs $A'_r, B'_s$ (`L107–110`):** Distinctness of all $11$ digits in $D_A^*$ and $13$ digits in $D_B^*$ inside $[0, k^L - 1]$ ensures deterministic tries with no leaf collisions. State counts satisfy $m' \le r + 11(L-1)r + 1 = (11L - 10)r + 1 < 11Lr$ (so complete DFA $\widetilde{A}'$ has $M = m' + 1 < 11Lr + 2$) and $n' \le s + 13(L-1)s + 1 < 13Ls$ (complete $N = n' + 1 < 13Ls + 2$). Since $0 \neq \mathsf{acc}_A, \mathsf{acc}_B$, neither has outgoing transitions, and both are entered only on the nonzero $L$-th digit of $\alpha_0, \alpha_1 \ge k^{L-1}$, we have $L(A'_r), L(B'_s) \subseteq \Sigma_k^+ \setminus \Sigma_k^* \mathtt{0}$. **PASS.**
3. **Block-Boundary Simulation & Myhill–Nerode Bound (`L112–128`):**
   - Because all hub states $P, Q$ and all internal trie states (depths $1, \dots, L-1$) are non-accepting, during any $L$-digit block $\beta(d)$ ($d \in \{22, 18, 16, 2, 60\}$) starting from hub states $P \times Q \times \{0, 1\}$, no transition can enter $Q^{A'}$, $Q^{B'}$, or $q_{\mathrm{acc}}$; uniqueness of $L$-digit base-$k$ carry-addition reproduces the base-$K$ hub transition table exactly with zero role-`5` hits, leaving $\delta_{C'}(q_0, x'_{(S_0, S_1)}) = (S_0 \times \{0\}) \cup (S_1 \times \{1\}) \subseteq P \times Q \times \{0, 1\}$ (with $Q^{A'} = Q^{B'} = \emptyset$).
   - On $y'_{(p, q, c)} = \beta(22)^{(1-p)\bmod r}\beta(18)^{(1-q)\bmod s}\beta(d_{\mathrm{acc}, c}^*)\mathtt{1}$, the shifts map $(p', q', c') \mapsto ((p'+1-p)\bmod r, (q'+1-q)\bmod s, c')$; reading $\beta(d_{\mathrm{acc}, c}^*)$ yields $\{(\mathsf{acc}_A, \mathsf{acc}_B, 1)\}$ (still with $Q^{A'} = Q^{B'} = \emptyset$ because pre-transition depth-$(L-1)$ trie states are non-accepting) iff $(p', q', c') = (p, q, c)$, and $\emptyset$ otherwise; final digit $\mathtt{1}$ transitions $(\mathsf{acc}_A, \mathsf{acc}_B, 1) \to q_{\mathrm{acc}} \in F_{C'}$.
   - Hence all $2^{2rs}$ words $\{x'_{(S_0, S_1)}\}$ are pairwise Myhill–Nerode inequivalent for $L(\widetilde{A}') \boxplus^R L(\widetilde{B}')$, giving $\mathrm{sc}(L(\widetilde{A}') \boxplus^R L(\widetilde{B}')) \ge 2^{2rs}$. Padding with unreachable non-accepting states for $M \ge 22L + 2, N \ge 26L + 2$ yields $g_k(M, N) \ge 2^{2rs} = 2^{\Omega_k(MN)}$ and $\log_2 g_k(M, N) = \Theta_k(MN)$ for every fixed $k \ge 2$. **PASS.**

---

## 3. Computational & AST Verification (Directly Executed)

1. **Primary verifier (`targets/jiraskova-0907.5072-dfa-positional-addition/verify.py`):**
   - Command: `.venv/bin/python -u targets/jiraskova-0907.5072-dfa-positional-addition/verify.py`
   - Output: `exit 0`, Suites 1–6 `ALL VERIFICATION SUITES PASS`.
   - External AST audit: `{'floats': [], 'truedivs': [], 'floordivs': [], 'float_calls': [], 'rands': []}`.
2. **Independent verifier (`targets/jiraskova-0907.5072-dfa-positional-addition/notes/indep_check_check-1.py`):**
   - Command: `.venv/bin/python -u targets/jiraskova-0907.5072-dfa-positional-addition/notes/indep_check_check-1.py`
   - Output: `exit 0`, `[1/5]`–`[5/5]` `ALL CHECKS PASSED`.
   - External AST audit: `{'floats': [], 'truedivs': [], 'floordivs': [371], 'float_calls': [], 'rands': []}` (`L371` is exact integer quotient `K // k` where `K = k^L`).
3. **Auditor's independent checks:**
   - Symbolic parametric check of Part I (`k >= 200`, all 240 triples) and Part II (`K >= 650`, all 9 regimes) confirmed zero unintended collisions.
   - Direct concrete base-2 binary integer witness for Theorem 2 (`k = 2, L = 10, r = 2, s = 2`, $m' = 101, n' = 133$): $u = 874162173972 \in L(A'_2)$ (40 bits, MSD=1), $v = 875026190338 \in L(B'_2)$ (40 bits, MSD=1), $u + v = 1749188364310$ (41 bits, MSD=1), matching $\beta(22)\beta(18)\beta(60)\beta(K-419)\mathtt{1}$ bit-for-bit.

---

## 4. Prior-Art & Novelty Status

- Reviewed `notes/watch-2-prior-art.md` (`GENUINELY OPEN + SCOPE MATCH`) and `notes/novelty-gate2-watch-6.md` (`NOVEL / CLEAR`), confirming no 2009–Nov 2026 publication establishes a $2^{\Omega_k(MN)}$ or $2^{(2+o(1))MN}$ deterministic state complexity lower bound for positional addition.

---

## 5. Non-Blocking Nits & Transparency Disclosures

1. **Section number in `arXiv:0907.5072v1` (`TARGET.md` `L2`, `PROOF.md` `L3`):** Both cite `Section 5 (e16_jiraskova.tex, L1192–1202)`. In `e16_jiraskova.tex`, only 3 sections are active (`1 Introduction`, `2 Constructing an NFA`, `3 Lower bounds`; two later `\section` headers are commented out), so `L1192–1202` is at the end of **Section 3** in `arXiv:0907.5072v1` (line numbers `L1192–1202` are already exact).
2. **Minor wording precision in `PROOF.md` `L81`:** `L81` says *"enters the accepting states $(A, 1, 0), (B, 1, 0) \in F$ via $(2, 0, 0, 0)$ and $(0, 2, 0, 0)$."* Under Lemma 1 (II)–(III), those transitions use $a = 2, c = 0$ with $B$ already finished at $1 \in F_B$ (rather than $b = 0$) and $b = 2, c = 0$ with $A$ already finished at $1 \in F_A$ (rather than $a = 0$). The liveness conclusion $x_{(\emptyset, \emptyset)} \in L(A_m) \boxplus^R L(B_n)$ is completely sound.
3. **Minor carry-1 margin slip in `PROOF.md` `L94, L102` and extra sharpness in `L124`:** `L94` and `L102` write `100..130 + 0..36 <= 166` (omitting carry $c \le 1$, which gives $\le 167 < 210 \le K - 440$). At `L124`, since depth-$(L-1)$ trie states are non-accepting, $Q^{A'}$ and $Q^{B'}$ remain strictly empty even right after $\beta(d_{\mathrm{acc}, c}^*)$.
4. **Scope & VoR disclosures (carry into `RESULTS.md`):**
   - Theorems 1–2 establish the logarithmic asymptotics $\log_2 g_k(M, N) = (2 + o(1))MN$ ($k \ge 200$) and $\log_2 g_k(M, N) = \Theta_k(MN)$ (all fixed $k \ge 2$) for LSB-first positional addition $\boxplus^R$; pinning the unlogged $2^{O(M+N)}$ factor, sharpening the $2 \le k \le 199$ leading constant to $2$, and MSB-first $\boxplus$ remain open for future work.
   - *JALC* 2010 full-text PDF (`DOI:10.25596/jalc-2010-121`) is login-gated per `notes/watch-2-prior-art.md`.
