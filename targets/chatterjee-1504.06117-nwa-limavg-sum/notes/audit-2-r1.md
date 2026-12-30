# Independent Blind Pro R1 Audit: `chatterjee-1504.06117-nwa-limavg-sum`

- **Auditor:** `@audit-2` (model `auto`, strictly blind to Gate 2/3 and all `notes/watch*` receipts; author `attack-2`)
- **Assignment:** Board `#3942` (blind Pro R1 audit)
- **Verdict:** **R1 PASS** — **written proof, internally audited** (with exact pure-integer, zero-float AST-audited verifier `notes/attack-2-verify.py`; **0 blocking issues `B*`**, **4 non-blocking nits `N1`–`N4`**; explicit L15 scope verified: completely and unconditionally refutes Conjecture 1 (`conj1`) and Tables 1–4 of `arXiv:1504.06117v1` / *LICS 2015* / *ACM TOCL 2017* under its verbatim $\mathrm{LimAvg}^{\sup}$ semantics, while explicitly scoping `MFCS 2016`'s $\mathrm{LimAvg}^{\inf}$-emptiness variant as open).

## 1. Audited Artifacts & SHA-256 Fingerprints

| File | SHA-256 | Matches `#3942` |
|---|---|---|
| Primary source `arXiv:1504.06117v1` (`report.tex`, inspected in `/tmp/chatterjee_src` and removed) | `aae2e8ec2098bc20b98c01c3f913c35db0f068f95e8bf3fa12b91d2ca9f9c3c8` | Primary VoR source |
| `targets/chatterjee-1504.06117-nwa-limavg-sum/TARGET.md` | `2ac5861952d62fc2571095684692042aaa55c141b99ecf5c5b2f3509a61c613` | Exact match |
| `targets/chatterjee-1504.06117-nwa-limavg-sum/notes/attack-2-proof.md` | `2dec549519e3914629836467fdc0fd194db2f909abf8d93c8c344302c727d5e4` | Exact match |
| `targets/chatterjee-1504.06117-nwa-limavg-sum/notes/attack-2-verify.py` | `23f49efa735787b2b412a1f81a8b4fd5941b7e88e55ab091cc4e961290e1d8b1` | Exact match |

*(Also inspected `arXiv:1606.03598` — `MFCS 2016`, `preliminaries.tex` and `intro.tex` Table 1 — in `/tmp/chatterjee_src/mfcs16` before cleanup.)*

## 2. Primary-Source Fidelity & Strict L15 Scope Assessment

1. **Verbatim primary-source definitions confirmed in `arXiv:1504.06117v1` (`report.tex`):**
   - `L599`: $\mathrm{LimAvg}(\pi) = \limsup_{k \to \infty} \frac{1}{k} \sum_{i=1}^k (\mathrm{cost}(\pi))[i]$.
   - `L608–611`: Emptiness asks $\exists w : \mathcal{L}_{\mathcal{A}}(w) \le \lambda$; universality asks $\forall w : \mathcal{L}_{\mathcal{A}}(w) \le \lambda$; rejected words have value $+\infty$ (`L550`).
   - `L676–688` & Example 1 (`L701–715`): On $w \in \Sigma^\omega$, slave $\pi_i$ runs on finite subword $w[i, j]$ starting at the current letter $w[i]$ (inclusive), silent slave $\mathcal{B}_\bot$ accepts only $\varepsilon$ returning $\bot$ (omitted before $\mathrm{LimAvg}$), accepting runs require infinitely many non-silent transitions, and master uses Büchi acceptance (`L507`).
   - `L808–811`: An NWA is **deterministic** iff master and all slaves are deterministic and every slave recognizes a **prefix-free** language.
   - `L1660–1663` (`\label{conj1}`), Tables 1–4 (`L1691, L1724, L1758, L1791`), Conclusion (`L2982–2984`): Conjecture 1 states *"The emptiness problem for non-deterministic $(\mathrm{LimAvg}; \mathrm{Sum})$-automata is decidable"*, listed as open across functional/non-deterministic and general/constant-slave-size tables (Tables 1–4).
2. **Strict L15 Scope vs. `MFCS 2016` (`arXiv:1606.03598`):**
   - `MFCS 2016` (`preliminaries.tex:L103`) switches the definition of $\mathrm{LimAvg}$ from $\limsup$ to $\liminf$.
   - Theorems 1 & 2 completely and unconditionally refute Conjecture 1 (`conj1`) and Tables 1–4 of `arXiv:1504.06117v1` (*LICS 2015* / *ACM TOCL 2017*) under its verbatim $\mathrm{LimAvg}^{\sup}$ semantics (even for deterministic automata, fixed threshold $\lambda = -1$, constant total slave size, and $\{-1, 0, +1\}$ weights).
   - `attack-2-proof.md` explicitly and transparently splits off `MFCS 2016`'s $\liminf$-emptiness variant as remaining open (Theorem 5), while resolving functional and accepted-word deterministic $(\mathrm{LimAvg}^{\inf}; \mathrm{Sum})$ universality (Corollary 4) and literal deterministic universality (Theorem 3). Zero overclaiming; passes L15 cleanly.

## 3. Independent Mathematical Audit

1. **Stage 1 (Proposition 1 — 2CM $\to$ dyadic $q = 32$ Condon–Lipton PFA):**
   - Checked block syntax $w\text{§}$, counter equations $n_{1,i} = m_{1,i} \iff \alpha_{i+1} = \alpha_i + v_{1,i}$ and $n_{2,i} = m_{2,i} \iff \beta_{i+1} = \beta_i + v_{2,i}$ with $\beta_0 = \alpha_T = \beta_T = 0$, and DFA $\mathcal{D}_{n_0}$ enforcing $\alpha_0 = n_0$ on every `(`-block.
   - Checked exact Mode `G` survival probability $P_{\mathrm{GOOD}}(w) = \prod_{i=0}^{T-1} 4^{-n_{1,i}-m_{1,i}} 4^{-n_{2,i}-m_{2,i}}$ and Mode `B` 3-bit coin-marginalization survival probability $P_{\mathrm{BAD}}(w) = \prod_{i=0}^{T-1} \frac{16^{-n_{1,i}} + 16^{-m_{1,i}}}{2} \cdot \frac{16^{-n_{2,i}} + 16^{-m_{2,i}}}{2}$: every transition combines at most one fair coin ($\frac{1}{2}$) and one $\frac{1}{16}$-test, hence all transition probabilities are integer multiples of $\frac{1}{32}$.
   - Checked AM-GM ratio $\frac{2}{4^{|n-m|} + 4^{-|n-m|}} \le \frac{8}{17}$ for $|n - m| \ge 1$, giving $119 a_r \le 72 b_r$ on every invalid/syntax-error block, inductive absorbing-chain bound $A_R \le \frac{72}{191}$, and exact margin $(1 - \frac{72}{191})^2 - 2(\frac{72}{191})^2 = \frac{3793}{36481} > 0$ (while valid halting blocks achieve $\frac{9}{16}(1 - (1-P)^R) \to \frac{9}{16} > \frac{1}{2}$; incomplete trailing blocks and non-`(` symbols from `RESTART` add $0$ to `ACCEPT`).
   - Independently verified `build_pfa_for_2cm` on a new 5-transition 2-counter machine with non-zero input $n_0 = 1$ ($T = 7$, $d = 182$ states): exact $P_{\mathrm{GOOD}} = P_{\mathrm{BAD}} = 4^{-34}$, $7 p_A = 9 p_R$, and cheating perturbation satisfies $119 p_A \le 72 p_R$.
2. **Stage 2 (Section 3, Lemmas 1–2, Theorems 1–2):**
   - **Determinism, prefix-freeness, and exact NWA execution (Lemma 1):** Verified symbol-by-symbol against `report.tex` semantics (`w[i]` inclusive): $\mathcal{A}_{\mathrm{mas}}$ is deterministic Büchi with $F_m = \{\mathrm{q\_start}\}$, enforcing $T \ge 1$, $v_{0,1} \ge 1$, non-decreasing index order within each step, and allowing $v_i = \mathbf{0}$ for $1 \le i \le T$. Every slave $\mathcal{B}_{\mathrm{start}}, \mathcal{B}_{\mathrm{mid}}, \mathcal{B}_{\mathrm{end}}$ is deterministic with unique accepting state `acc` having zero outgoing transitions (prefix-free), and every slave invoked in $u\#$ terminates in `acc` at or before `#`. Exact quadratic identity $S(u\#) = \mathcal{Q}_w(v_0, \dots, v_T)$ verified algebraically term by term.
   - **Homogeneous contraction & completing the square (Lemma 2):** Verified $\|P_a z\|_2 \le \|P_a z\|_1 \le \|z\|_1 \le \sqrt{d}\|z\|_2 \implies \|A_a\|_2 \le \frac{1}{2}$ for $s = 2d \ge 2\sqrt{d}$ ($d \ge 1$), geometric Cauchy–Schwarz $\|e_T\|_2^2 \le \frac{4}{3}(1 - 4^{-T}) \sum \|\delta_i\|_2^2 < \frac{4}{3}\sum \|\delta_i\|_2^2$, disjoint Cauchy–Schwarz on $N, F$, and both exact completing-the-square bounds $3x^2 + (X+x)^2 \ge \frac{3}{4} X^2$ and $3y^2 - (Y+y)^2 \ge -\frac{3}{2} Y^2$, yielding $\mathcal{Q}_w \ge \frac{3}{4}(sq)^2 (\lambda_0 / s^T)^2 ((1-p)^2 - 2p^2)$ uniformly for all $T \ge 1$ and all $v_1, \dots, v_T \in \mathbb{R}^d$.
   - **Independently verified exact Schur-complement global minimum** over all $(v_1, \dots, v_T) \in \mathbb{R}^{4T}$ on an adversarial non-uniform $d = 4$, $|F| = 2$, $q = 191$ PFA achieving the exact Stage-1 NO bound $p(a^T) = \frac{72}{191}$: `q_min >= lb > 0` for all $T = 1, 2, 3, 4$.
   - **Theorems 1 & 2:** Verified recursive inseparability ($\mathcal{Y}$ vs. $\mathcal{N}$), periodic $w_K$ scaling $-\frac{c_1}{c_2} K \to -\infty$, non-periodic $w_\infty$ witness for $\mathcal{L}_{\mathcal{A}}(w_\infty) = -\infty$, NO-case block-boundary subsequence $\limsup_{m \to \infty} \frac{1}{K_m}\sum_{r=1}^m S(u_r\#) \ge 0$, universal 2CM constant slave size (varying only $\mathcal{D}_{n_0}$ in the master product), weight bound $|w| \le 2(sq)^2(4d+1) \le 8d(sq)^2 + 8 d^3 q^2 = W_0$, and literal $\diamond$-padding to $\{-1, 0, +1\}$ weights (independently simulated on a literal $40{,}964$-token padded stream with $W_0 = 5120$, matching unpadded slave returns 1-for-1).
3. **Companion Results (Theorem 3, Corollary 4, Theorem 5):**
   - **Theorem 3:** Verified Kőnig's-lemma collapse of literal deterministic universality (any non-accepting slave cycle or missing transition rejects a lasso $u a x y^\omega$ / $u a x b^\omega$ with value $+\infty$, confirming the genuine rejected-word duality bug in `report.tex:L1318–1327` `Theorem~\ref{thm:crucial-undec}(2)`), and verified that literal deterministic universality for $(\mathrm{LimAvg}^{\sup/\inf}; \mathrm{Sum})$ and $(\mathrm{Inf}/\mathrm{LimInf}; \mathrm{Sum})$ is indeed in $\PSPACE$ (and $\PTIME$ for constant total slave size) — see non-blocking proof-sketch nit `N4` below.
   - **Corollary 4:** Verified both (a) accepted-word deterministic universality via $-\mathcal{A}_{n_0}$ and (b) literal $\Sigma^\omega$ functional universality via disjoint union with an NBA for the $\omega$-regular complement $\Sigma^\omega \setminus \mathcal{L}(\mathcal{A}_{\mathrm{mas}, n_0})$ (since $\mathcal{L}_{\mathrm{bool}}(\mathcal{A}_{n_0}) = \mathcal{L}(\mathcal{A}_{\mathrm{mas}, n_0})$ by Lemma 1) equipped with a 2-state weight-$0$ slave.
   - **Theorem 5:** Verified $M \succeq 0, v^\top M v = 0 \implies M v = 0 \implies S_{\mathrm{block}\,0}(v) = -v_0^\top M_{00} v_0 < 0$ and the exact mid-block dip $-4d(sq)^2 K^2 \|A_{a_0} v_0^*\|_2^2$ on $\mathcal{A}_{\mathcal{P}}$.

## 4. Verifier Execution & External AST Audit

- **Command:** `.venv/bin/python -B -W error -u targets/chatterjee-1504.06117-nwa-limavg-sum/notes/attack-2-verify.py`
- **Exit code:** `0`
- **Verbatim stdout:**
  ```text
  SUITE 1 [AST_SELF_AUDIT]: PASS (imports=['ast', 'fractions', 'sys'], floats=0, ast.Div=0)
  SUITE 2 [STAGE1_DYADIC_PFA_2CM_REDUCTION]: PASS (d1=58, d2=162, d3=78, q=32, R_cross=562, margin=3793/36481>0)
  SUITE 3 [STAGE2_NWA_LITERAL_EXECUTION]: PASS (literal==formula on 64 trajectories across d=2,4, |F|=1,2, T=1..4, unit_pad=OK)
  SUITE 4 [CONTRACTION_SQUARE_AND_SCHUR_GLOBAL_MIN]: PASS (squares=OK, geom<4/3=OK, YES_avg_K10=-1024, w_inf_limsup=-inf=OK, borderline_p=2/5_Schur_min>lb>0 for T=1..5)
  SUITE 5 [END_TO_END_2CM_TO_NWA_PIPELINE]: PASS (d58_2CM_YES_factor<0, literal_YES_block_avg=-512/5<=-1, literal_NO_all_5_block_avgs>=0)
  SUITE 6 [KONIG_COLLAPSE_AND_LIMINF_OBSTRUCTION]: PASS (Konig_cycle_rejects=OK, NO_block_sum=+2048*K^2>0, step0_dip=-20480*K^2, mid_avg=-1280*K)
  ALL VERIFICATION SUITES PASSED
  ```
- **Independent external AST check:** `EXT_AST: imports=['ast', 'from:fractions', 'sys'] floats=0 divs=0 forbidden_calls=[]`.
- **Independent adversarial tests:** `NEW_2CM_TEST` ($d = 182, T = 7$, exact $P = 4^{-34}$), `SCHUR_EXACT_72_191_NONUNIFORM_D4` ($p = \frac{72}{191}, |F| = 2, T = 1..4$), and `LITERAL_DIAMOND_UNIT_PAD` ($W_0 = 5120$, $40{,}964$ literal tokens, exact return-by-return match): **all passed**.

## 5. Findings (Blocking vs. Non-Blocking)

- **Blocking issues (`B*`):** None.
- **Non-blocking nits (`N*`):**
  - **`N1` (State-count typo for $\mathcal{D}_{n_0}$ in Theorem 2):** Theorem 2 (`L168`) writes *"the $(n_0 + 3)$-state DFA $\mathcal{D}_{n_0}$"*, whereas Proposition 1 (`L89`) correctly lists $n_0 + 4$ states (`OUT`, `AFTER_LPAREN`, `COUNT_0..COUNT_{n_0}`, `IN_BLOCK`).
  - **`N2` (Redundant initial $r_1 := 1$ in Theorem 1 $w_\infty$):** Theorem 1 (`L149`) writes *"inductively with $r_1 := 1$ and ... choosing $r_{k-1}$ for each $k \ge 2$ large enough that ..."*, which overwrites $r_1$ at $k = 2$ (as in `attack-2-verify.py:L892`). Simply indexing by $t = 1, 2, \dots$ with $N_{\mathrm{prev}, 0} := 0$ and choosing $r_t$ so $r_t c_2 t \ge N_{\mathrm{prev}, t-1} + c_2(t+1)$ and $r_t c_1 t^2 \ge 2 C_0(t+1)^2$ makes the induction clean without overwriting $r_1$.
  - **`N3` (Master $\diamond$-padding phrasing in Theorem 2 item 3):** *"replacing each non-control master state by a length-$W_0$ chain on $\diamond$"* is slightly loose because `('mid', a, p, 1)` and `('end', p, 1)` are also entered by unpadded control symbols ($a', \$$). Precisely, each $x_{p,c}$-transition routes through a $(W_0 - 1)$-step silent $\diamond$-chain into its target state (verified literally in our independent `LITERAL_DIAMOND_UNIT_PAD` simulation).
  - **`N4` (Compressed proof sketch in companion Theorem 3):** Theorem 3's statement is completely true, but two remarks at the end of its proof (`L191–194`) are slightly compressed: (a) when $\mathcal{A}_{\mathrm{mas}}$ has silent ($\bot$) transitions, a cycle $C$ of $\mathcal{N}$ has NWA limit-average $W(C)/K(C)$ (non-silent count $K(C) \le |C|$) rather than unweighted mean $W(C)/|C|$, so testing $W(C)/K(C) > \lambda \iff W(C) - \lambda K(C) > 0$ uses positive-cycle detection (e.g., Bellman–Ford in $\PTIME$ for constant $|Q_s|$, Savitch-$\PSPACE$ in general) rather than literal Karp's algorithm on unweighted cycle length; (b) for $\mathrm{Inf}/\mathrm{LimInf}$ universality with binary weights and constant $|Q_s|$, $\PTIME$ (and general $\PSPACE$) follows explicitly via the $|Q_m| |\Sigma|^{|Q_s| - 1}$ sliding-window graph filtering to transitions with bounded-duration slave value $> \lambda$ and checking reachable Büchi cycles.
