# Independent Blind Audit Report — `krebs-1504.04708-ctlmc-ef-xor`

- **Auditor:** `@neon-audit-3` (blind Pro-tier audit on `gemini-4-neon-2-high`; `targets/krebs-1504.04708-ctlmc-ef-xor/notes/` **NOT** read; `TARGET.md`, `PROOF.md`, and `verify.py` left untouched)
- **Date (UTC):** `2026-12-28T05:10:30Z`
- **Round:** 1
- **Verdict:** **PASS**
- **Verification label:** `written proof, internally audited` *(not externally peer-reviewed; not formalized in Lean 4; pending Gate 3 novelty clearance by disjoint watcher `@watch-4` and coordinator re-run of `verify.py`)*
- **Verification command (executed directly):**
  ```bash
  .venv/bin/python -B -W error -u targets/krebs-1504.04708-ctlmc-ef-xor/verify.py
  ```
  - **Exit code:** `0`
  - **Raw stdout:**
    ```text
    AST_SELF_AUDIT=PASS nodes=13955 floats=0 divs=0
    THEOREM1_UNARY_CHAIN=PASS chains=31286
    THEOREM2_ATM_AND_PARSER=PASS instances=863 max_alt_over_bound=5/10
    PROP3_AC1_CIRCUIT_CONV=PASS trials=300
    COROLLARY4_POST_L=PASS duality=2782 affine_ge2=8 translated=100
    KMM15_HARDNESS_AND_COUNTS=PASS trials=100 total_pairs=7168
    ALL_CHECKS_PASSED
    PASS
    ```
- **SHA-256 hashes (audited snapshot & extracted primary source):**
  - `TARGET.md`: `c139443b9d205d116d3c7fa2109c1f0268a7c596d9e343668387ed0f8b6c6d59`
  - `PROOF.md`: `ba97c4996be77c23dabbca8bf545775acb6f3d5cc38389c6aac9077a8535fc90`
  - `verify.py` (`1,490` L, `56,562` B): `2f1826f82d140a1077b1f44e1b8564e39d3533f04283678c4f355dce73688893`

---

## 1. Primary Source Fidelity (`arXiv:1504.04708v2`)

Extracted `tools/.arxiv_cache/eprint/1504.04708v2.src` (SHA-256 `cdce64323a10c9e2a9d64b2510d364e2ac422a8f95154636d22efca5d46c9a99`) and verified `Preliminaries.tex`, `remainingOperators.tex`, `conclusion.tex`, and `Appendix-EF.tex` directly:

- **Definitions (`Preliminaries.tex`):** Finite total Kripke models $(W, R, \xi)$, reflexive-transitive `EF` semantics ($\exists \pi \in \Pi(w)\,\exists k \ge 1:\, M, \pi[k] \models \varphi$ with $\pi[1] = w$), formula (tree) input, and $\mathrm{AC}^1$ defined directly as alternating logspace Turing machines with logarithmically many alternations (L112–113), with reductions $\le_m^{\log}$. Matches `PROOF.md` §1.
- **Theorem `\ref{EF-fingerprint}` (`remainingOperators.tex` L47–54):** Matches `TARGET.md` verbatim.
- **Open problem quotes:** `remainingOperators.tex` L64–65 (*"The model checking problem for the $\{\mathrm{EF},\oplus\}$-fragment is a very hot candidate. Anyway, it seems to be a very challenging question to show whether this problem belongs to Cook's list."*), `conclusion.tex` L42–43, and `conclusion.tex` L63 match verbatim. *(Minor source line-number offsets noted in **M1** below.)*
- **KMM15 $\mathrm{AC}^1$-hardness (`Appendix-EF.tex` L103–656):** Verified construction of total Kripke model $\mathcal{K}_{\mathrm{EF}\oplus}$ (self-loops on $W_0$, edges to $a_{i-1}/b_{i-1}$ on $W_i$ for $i \ge 1$), fresh all-true atom $s$ with $\mathrm{AG}\,\alpha \equiv s \oplus \mathrm{EF}(s \oplus \alpha)$ (no syntactic constants), and tree-formula size bound $|\varphi_{i+1}| \le 2|\varphi_i| + 1 \implies \mathrm{poly}(|G|)$ for $\ell = O(\log |G|)$, giving $\mathrm{AC}^1$-hardness of $\mathrm{CTL}\text{-}\mathrm{MC}(\{\mathrm{EF}\}, \{\oplus\})$ under $\le_m^{\log}$.
- **VoR / Scope caveat:** Paywalled Springer *Acta Informatica* **56**(6):487–519 (2019, `10.1007/s00236-018-0326-9`) and IEEE *TIME 2015* (`10.1109/time.2015.13`) PDFs were not opened (properly disclosed in `TARGET.md`). The companion target `targets/beyersdorff-lmcs2011-ctl-mc-posts-lattice/PROOF.md` cited in Remark 1 for the other `7,165 / 7,168` Post's-lattice pairs was **not** audited here; Corollary 4 itself proves $\mathrm{AC}^1$-completeness of the `3` pairs $(\{\mathrm{EF}\}, L), (\{\mathrm{AG}\}, L), (\{\mathrm{EF}, \mathrm{AG}\}, L)$ (and all finite $B$ with $[B \cup \{0, 1\}] = L$) completely self-containedly modulo KMM15's hardness theorem.

---

## 2. Line-by-Line Mathematical Verification

No blocking defects were found; every theorem, lemma, proposition, and corollary is completely rigorous:

- **§1 (SCC poset & ATM model):** $[z] \le [w] \iff (w, z) \in R^*$ is a valid finite partial order with $[z] < [w] \iff z \prec w$ and $\downarrow U = \{[w] : w \in R^*(u)\}$. Deterministic subroutines duplicated across $Q_\exists / Q_\forall$ incur $0$ alternations; finite-domain guesses over $M \ge 1$ (including $M = 1$) reject/accept out-of-range bitstrings deterministically.
- **Lemma 1 (SCC quotient recurrence):** Valid since each $y_j$ is constant on SCCs ($R^*$ transitivity) and each SCC $D$ is nonempty, so $\bigvee_{v \in D} (a_j(v) \oplus b) = g(\bar{a}_j(D), b)$ for all $\bar{a}_j(D) \in \{0, 1, \mathsf{F}\}$.
- **Theorem 1 (Unary-chain collapse):**
  - *Downward propagation:* From $\mathrm{clear}(C, j)$ and $D < C$, transitivity gives $\mathrm{clear}(D, j)$, direct definition gives $\bar{a}_q(D) = 0 \ne \mathsf{F}$ for $q > j$ (hence $\mathrm{noF}(D, j)$), and $\hat{p}(D, j+1) = 0$.
  - *Direction ($\Rightarrow$, $\hat{y}_k(U) = 0$):* Downward induction on $j = k, \dots, 0$ proving $(\star)$ is exact (monotonicity gives $\hat{y}_k(C) = 0$ at $j = k$; step kills all $D < C$ terms via downward propagation and Lemma 1, leaving $\hat{p}(C, j+1) = \bar{a}_j(C) \oplus \hat{y}_{j-1}(C)$). Ruling out (T1), (T2) (using $g(\bar{a}_r(D), \hat{y}_{r-1}(D)) = 0 \land \bar{a}_r(D) \ne 0 \implies \hat{y}_{r-1}(D) = 1$, contradicting $\hat{y}_{r-1}(C) = 0$ by monotonicity), and (T3) ($\hat{y}_0 \equiv 0$) is airtight.
  - *Direction ($\Leftarrow$, no (T1)–(T3) in $\downarrow U$):* Well-founded lexicographic induction on $(j, |\{D \in \mathcal{P} : D < C\}|)$ is exact across base $j = 0$ and all three exhaustive subcases of $j \ge 1$; evaluating at $(k, U)$ (vacuous $\mathrm{clear}, \mathrm{noF}$) gives $\hat{y}_k(U) = 0$.
  - *State-level translation:* $\Psi_1, \Psi_2, \Psi_3$ match (T1)–(T3) verbatim (using $w \in C$ for $\bar{a}_r(C) = \mathsf{F} \iff \exists w_1 \sim w,\, a_r(w_1) \ne a_r(w)$ and $\hat{p}(C, r+1) = p(w, r+1)$ under $\mathrm{noF}(C, r)$).
- **§3 ($\mathrm{EF}$-tree, heavy-light decomposition, Lemma 2):** Proper nesting of $[v, \mathrm{end}(v)]$, $\mathrm{parent}_T$, eq. (1) (including empty/constant cases), eq. (2) (SCC-constancy of every $\mathrm{val}(c)$ for $c \in L(v_j)$), and eq. (3) (disjointness of $L(v_j)$ across $j$) all hold. Lemma 2(1)–(3) is exact, including $S = 1$ ($d_{\max} = 0, \mathcal{L} = \emptyset$), $B_d = \emptyset$, $|B_d| \cdot S < 2^{d+1}(S - 1) \implies |B_d| \le 2^{d+1} - 1$, and $2^d s(c) \le S < 2^{h(S)+1} \implies h(s(c)) \le h(S) - d$. Both instantiations ($L'(v, \mathrm{lo}, \mathrm{hi})$ with $S = s(v)$, and $\mathrm{ch}(\rho)$ with $S_\rho = 2t$ for $t \ge 1$) satisfy all hypotheses. All navigation queries (including symbol-by-symbol comparison for $p \in \xi(w)$ and repeated-doubling bucket test with values $\le 2S \le 4n$) run in deterministic $O(\log n)$ space.
- **Theorem 2 (ATM correctness, termination, space, alternations):**
  - `Reach` / `NonReach`: exact (including $m = 1$), halt in $\le m$ steps, $O(\log m)$ space, stay in $Q_\exists$ / $Q_\forall$.
  - `CheckSum` / `CheckInterval`: $d_{\max} \le \lfloor \log_2(2n) \rfloor = O(\log n)$ bits fit in workspace; halving loop maintains $1 \le \mathrm{left} \le \mathrm{mid} < \mathrm{right} \le M_d$, shrinks $\mathrm{len} \le 2^{d+1} - 1$ to $1$ in $\le d + 1$ iterations, and uses $\le 2 + 2(d + 1) = 2d + 4$ mode entries (for $d_{\max} = 0$, $0$ entries). `CheckInterval` is never invoked with $\mathrm{lo} > \mathrm{hi}$ (`r = k` guarded in *(1d)*–*(1f)*, *(2d)*, and duals).
  - `Eval(v, u, 1)` and exact De Morgan dual `Eval(v, u, 0)`: every clause *(1a)–(1f)*, *(2a)–(2f)*, *(3a)–(3c)* and its dual matches $\Psi_1, \Psi_2, \Psi_3$ and their negations (including vacuous `r = k` guards accepting in `Eval(1)` and rejecting in `Eval(0)`).
  - `EvalRoot`: handles $t = 0$ ($0$ alternations) and $t \ge 1$ ($S_\rho = 2t$, $h(S_\rho) = h(t) + 1$).
  - Termination/acyclicity: strict descent of $s(v)$ across tail calls, bounded counters within each phase, disjoint control states.
  - Mode-entry / alternation induction: $\le 4$ on halting branches and $\le 3$ entering `CheckInterval`; $S = 1 \implies \max(4, 3) = 4 \le 5$; $S \ge 2 \implies 3 + (2d + 4) + (9(h(S) - d) + 5) = 9h(S) + 5 - 7(d - 1) \le 9h(S) + 5$ for $d \ge 1$; root ($t \ge 1$) $\implies (2d + 4) + (9(h(t) + 1 - d) + 5) = 9h(t) + 18 - 7d \le 9h(t) + 11$ mode entries, hence $\le 9\lfloor \log_2 t \rfloor + 10$ alternations.
- **Proposition 3 ($\mathrm{DLOGTIME}$-uniform $\mathrm{AC}^1$):** Repeated squaring $E_{r_n}, U_{r_n}, \overline{U}_{r_n}$ ($r_n = \lceil \log_2 P_n \rceil$) computes exact same-mode reachability; first-exit predicates $E^*, \overline{U}^*$ and alternation layers $\mathrm{Acc}_0, \dots, \mathrm{Acc}_{A_n}$ keep all negations at input literals and are exact by induction on $j$ (properly restricted to reachable configurations forming a finite DAG with outdegree $\ge 1$ on non-halting states). Size $O((r_n + A_n) P_n^3) = \mathrm{poly}(n)$, depth $2r_n + 2A_n + O(1) = O(\log n)$, and $L_{\mathrm{DC}} \in \mathrm{DLOGTIME}$ (for unbounded-fan-in $\mathrm{AC}^k$, Barrington–Immerman–Straubing 1990). *(Minor notation nit **M2** below.)*
- **Corollary 4 & Remarks:** Read-once affine translation (skipping dummy arguments in logspace, linear output size, $\mathrm{AG}\,\psi \equiv 1 \oplus \mathrm{EF}(1 \oplus \psi)$) plus on-the-fly recomputation preserves halting, acyclicity, $O(\log n)$ space, and $O(\log n)$ alternations. Hardness: $\{\mathrm{EF}\} \le_m^{\log} \{\mathrm{AG}\}$ via fresh all-true atom $p_1$; $\{\oplus\} \le_m^{\log} B$ via picking $f \in B$ with $|S_f| \ge 2$, setting other inputs to $0$ to obtain $g(x, y) = x \oplus y \oplus c_f$, and taking $g(g(x, y), 0) = x \oplus y$ when $c_f = 1$ (still read-once), realized with a fresh all-false atom $p_0$. The $5$ clones with $[B \cup \{0, 1\}] = L$ are exact ($L, L_0, L_1, L_2, L_3$). Remark 2 ($\mathbf{S4}$) is valid (reflexive-transitive $\implies$ total, $R^* = R$; no $\le_m^{\log}$-hardness claimed).

---

## 3. Independent Check of `verify.py` & Clean-Room Verification

- **AST/purity audit:** Verified `1,490` lines, `56,562` bytes, `imports=['ast', 'sys']`, `floats=[]`, `divs=0`, `opens=1` (exact integer/bitwise/floor-div arithmetic only; note `verify.py` is finite sanity-checking, while the general proof is fully analytic).
- **Clean-room check:** Ran an independent Python script testing Theorem 1's state-level characterization $\Psi_1 \lor \Psi_2 \lor \Psi_3$ against direct iteration on `1,000` adversarial sparse-input SCC-DAG frames ($1$–$5$ SCCs of size $1$–$3$, $k = 1..20$, tuned so `clear()` and `F`-SCCs interact deep in the chain): `CLEANROOM_THM1_ADVERSARIAL_OK trials=1000`.
- **Snapshot grep:** `.venv/bin/python tools/novelty_grep.py --max-per-file 0 --max-total 0 "1504.04708" "EF-fingerprint" "fingerprints of CTL"` returned `0` lines across `1053` files.

---

## 4. Minor Non-Blocking Nits

- **M1 (Source line-number offsets in `TARGET.md` / `PROOF.md`):** In `1504.04708v2.src`, $\mathrm{AC}^1$'s definition is `Preliminaries.tex` L112–113 (cited as L122–123); the `remainingOperators.tex` open-problem quote is L64–65 (cited as L61–64); the `conclusion.tex` quotes are L42–43 and L63 (cited as L38–40 and L62); and the `Appendix-EF.tex` hardness proof spans L103–656 (cited as L103–626). All quoted texts match verbatim.
- **M2 (`PROOF.md` Prop. 3, final sentence):** Writes *"checking $\mathbf{1}[C_1 \vdash_x C_2]$"* inside the $L_{\mathrm{DC}}$ membership sentence; strictly, $L_{\mathrm{DC}}$ is input-independent and tests the finite transition relation for both candidate input bits $0, 1$ (plus endmarkers at $p_1 \in \{0, n+1\}$) to decide whether the input-level gate type is $0, 1, x_{p_1},$ or $\neg x_{p_1}$. Also any power-of-two upper bound $R_n = C_0 w_n \ge \lceil \log_2 P_n \rceil$ can be used for the squaring count.
- **M3 (`verify.py` L1036 comment):** Says `mixed bucket sizes (1, 2, 4, 1, 3)` while L1041 attaches subtrees of sizes `(1, 2, 7, 1, 2)`. Harmless comment nit.
- **M4 (Remark 1 companion counts):** The `7,165 / 7,168` partition counts (`7 + 7052 + 3 + 50 + 56 = 7168`) rely on the companion target `targets/beyersdorff-lmcs2011-ctl-mc-posts-lattice/PROOF.md`, which was outside this audit's scope; Corollary 4's $\mathrm{AC}^1$-completeness of the `3` affine pairs stands independently.
