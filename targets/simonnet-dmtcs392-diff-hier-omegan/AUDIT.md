# Blind Adversarial Audit: `simonnet-dmtcs392-diff-hier-omegan`

- **Target:** Pierre Simonnet and Benoit Cagnard, *"Baire and automata"*, *Discrete Mathematics and Theoretical Computer Science (DMTCS)* Vol. **9:2** (2007), pp. 255–296 (`doi:10.46298/dmtcs.392`, `hal:hal-00966518`), Section 12.2, p. 287 (PDF p. 33), Q1 only (regular $\omega^n$-word languages in the product topology; Q2 on $S2S$-definable tree languages remains open in [../simonnet-dmtcs392-diff-hier-s2s/TARGET.md](../simonnet-dmtcs392-diff-hier-s2s/TARGET.md)).
- **Audited Artifacts:**
  - [TARGET.md](TARGET.md)
  - [PROOF.md](PROOF.md)
  - [verify.py](verify.py)
- **Verdict:** **`PASS`** *(Pass-2 re-check; upgraded from Pass-1 `MINOR_NITS` after all four minor nits and two editorial items were cleanly resolved with zero regressions)*

---

## Executive Summary

Theorem 1 in [PROOF.md](PROOF.md) — proving that for every integer $n \ge 1$ and finite alphabet $A$ with $|A| \ge 2$, the Hausdorff–Kuratowski difference hierarchy of open sets $D_\xi(\mathbf{\Sigma}_1^0(A^{\omega^n})) \cap \mathbf{Auto}(A^{\omega^n})$ in the product topology has **exact order type $\omega^n$**, with every degree strictly below $\omega^n$ (non-self-dual, dual, self-dual, and clopen) inhabited and no additional limit-level degrees — is **structurally sound, genuinely original, and mathematically complete at the core**. Every major engine of the proof (Hausdorff residue characterization, Lemma 4 finite-union tuple-weight collapse, Büchi–Shelah block transition profile factorization, Claim 1's continuous-slice trick for non-$\mathbf{\Delta}_2^0$ fibers $\tau^{-1}(t)$, bottom-up SCC-DAG induction with König's Lemma and $m_r \le |P|! + 1$, product-XOR Lemma 5 with exact limit-limit `sup`, inductive $J_r$ construction, and Part 3 compactness) survived line-by-line adversarial scrutiny. [verify.py](verify.py) is non-tautological, uses strictly pure `+,-,*` integer arithmetic, and passes deterministically across `PYTHONHASHSEED=1,2,3` (`RC=0`).

We identified **four concrete Minor Nits** in [PROOF.md](PROOF.md) (one omitted `\cap \mathbf{Auto}(A^{\omega^n})` on the RHS of Theorem 1 Part 1, one non-open difference mislabeled as an open neighborhood in Lemma 1, one false reduction of $\star = \oplus$ to $\star = \cap$ by complementation in Lemma 3, and one underspecified nondeterministic run-latch for $r_j < n - 1$ in $L_\xi$) plus two tiny editorial polish items in [TARGET.md](TARGET.md). All four are 1-to-2-sentence local repairs with zero structural impact on the proof.

---

## 1. Primary-Source Fidelity, Topology, and Scope Audit

- **VoR PDF verification:** Downloaded the canonical Episciences VoR PDF (`https://dmtcs.episciences.org/392/pdf`, `446,074` bytes, `42` pages, SHA-256 `2ba58a8a551ba9a15f664c95bfd88ac5f05bc1c18440d62d5a02782aa8520251` — exact match to [TARGET.md](TARGET.md)). Verified masthead (`DMTCS vol. 9:2, 2007, 255–296`, `received 15 Jan 2005, revised 16 Aug 2005, accepted 17 Oct 2005`), Definitions 8–9 (pp. 272, 274: $D_\xi(\mathbf{\Sigma}_1^0)$ and Hausdorff derivation $F_\alpha$), product topology on $A^\omega$ and $2^{\omega^n}$ (pp. 258, 281), and §12.2 p. 287 Q1.
- **Scope & non-claims:** Both [TARGET.md](TARGET.md) and [PROOF.md](PROOF.md) clearly distinguish $D_\xi(\mathbf{\Sigma}_1^0(A^{\omega^n})) \cap \mathbf{Auto}(A^{\omega^n})$ (topological open witnesses, established) from $D_\xi(\mathbf{\Sigma}_1^0(\mathbf{Auto}(A^{\omega^n})))$ ($\omega^n$-regular open witnesses, explicitly not claimed), keep Q2 ($S2S$-definable tree languages) out of scope, and include explicit non-peer-review / non-Lean-4 disclaimers.
- **Citations verified:** Bedon (1996, *TCS* **156**:119–144, *"Finite automata and ordinals"*, `doi:10.1016/0304-3975(95)00006-2`) and Finkel–Simonnet (2009, *Fundam. Inform.* **95**(2–3):287–303, *"On Recognizable Tree Languages Beyond the Borel Hierarchy"*, `doi:10.3233/fi-2009-151`, verified via CrossRef API) are exact.

---

## 2. Line-by-Line Mathematical Audit

### Section 2 (Lemmas 1–4)
- **Lemma 1 (Hausdorff Residue Characterization):** Both directions and parity cases (even/limit vs. odd $\xi$) hold rigorously; see **Nit 2** for a wording slip at L42.
- **Lemma 2 (Continuous Pushforward, Open Restriction, Arbitrary $W$):** All three parts verified by transfinite induction; Lemma 2(3) for arbitrary $W \supseteq C \cap V$ is exact and matches how it is invoked in Lemma 4 and Claim 1.
- **Lemma 3 (Hessenberg Additivity):** The transfinite induction on $\alpha \oplus \beta$ (handling $0$, limit $\alpha$ or $\beta$, and successor $\alpha = \alpha_0 + 1, \beta = \beta_0 + 1$ with $\gamma = \alpha_0 \oplus \beta = \alpha \oplus \beta_0$ and $\gamma + 1 = \alpha \oplus \beta$) is 100% sound for every binary Boolean operation $\star \in \{\cap, \cup, \setminus, \oplus\}$; see **Nit 3** for the false complementation reduction at L65.
- **Lemma 4 (Finite-Union Collapse Operator):** Verified every step, including $t = 0$, left-distributivity $\mu \cdot a + \mu = \mu \cdot (a + 1)$, minimal-$a_i^*$ selection on $V$, Lemma 2(2)–(3) application, and pigeonhole emptiness at $s = t(m - 1) + 1$.

### Section 3 (Exact Upper Bound)
- **§3.1 (Deterministic level detector & basic clopen regularity):** Checked `lvl` $\in \{0, \dots, n\}$ across successor steps and limits $\lambda = \omega^e \cdot q$ ($\omega \nmid q$); verified CNF counters $(c_{m-1}, \dots, c_0)$ stabilize at all indices $\ge e$ on the cofinal tail below any level-$e$ limit $\lambda$, making limit transitions $\delta_{\mathrm{lim}}(V, \cdot)$ well-defined and deterministic.
- **§3.2 Step 1 (Büchi–Shelah factorization):** Checked visited-state set $S(\alpha) = \{\rho(\beta) : \beta < \alpha\}$ stabilization strictly before every limit $\lambda \le \omega^{n-1}$, exact gluing of block runs with $\mathrm{Inf}(\rho, \omega^n) = \{q : \exists^\infty i,\, q \in V_i\}$, McNaughton determinization $\mathcal{M} = (P, T, \delta, p_0, \mathcal{F})$ on $T = \tau(X)$, and shift preimages $L_q = \sigma_{u_q}^{-1}(L) \in \mathbf{\Delta}_2^0(X^\omega)$ for all reachable $q \in P$.
- **§3.2 Step 2 (Claim 1 & ($\star$)):** Checked basic clopen $U_0 \ni w_0$ giving $\tau(U_0) \subseteq \lambda(w_0)$ and $\Delta_{X_0}(w'_0) \subseteq \Delta_{X_0}(w_0)$, both $n = 1$ and $n \ge 2$ cases, empty $\mathcal{J} = \emptyset$ fallback ($\xi = 1$), the key slice trick $E_J = \iota_{y_J}^{-1}(L_q) \cap U_0 \in \mathbf{\Delta}_2^0(A^{\omega^{n-1}}) \cap \mathbf{Auto}(A^{\omega^{n-1}})$ (completely bypassing non-$\mathbf{\Delta}_2^0$ individual fibers $\tau^{-1}(t)$!), additive indecomposability of $\omega^{n-1}$ under $\oplus$ giving $\beta_1 = \beta^{\oplus |\lambda(w_0)|} < \omega^{n-1}$ and $\xi = (\gamma \oplus \beta_1)^{\oplus M} < \omega^{n-1}$, and iteration ($\star$).
- **§3.2 Step 3 (Bottom-up SCC-DAG induction):** Checked base terminal SCC $C_1$, trivial singleton SCCs ($K_q = \emptyset$ vacuously), non-trivial SCCs via König's Lemma compactness on finite $\lambda(w_j) \subseteq T$, collapse ruling out non-constant $L_q$ on $K_q$ via Hausdorff's theorem on Polish $X^\omega$, monotonicity $m_i = |T_{i-1}|(m_{i-1} - 1) + 2 > m_{i-1}$, and exact factorial bound $m_r \le |P|! + 1$.

### Section 4 (Exact Lower Bound & Part 3)
- **Lemma 5 (Product-XOR Formula):** Verified Part 1 (including the boundary case $\eta_A(x) = \alpha, \eta_B(y) = \beta$), Part 2 (including the exact limit-limit identity $\alpha \oplus \beta = \sup(\{\alpha' \oplus \beta : \alpha' < \alpha\} \cup \{\alpha \oplus \beta' : \beta' < \beta\})$ via smallest Cantor-normal-form terms $\omega^a, \omega^b$), and Part 3.
- **Inductive $J_r \in \mathbf{Auto}(A^{\omega^{r+1}}) \cap (D_{\omega^r} \setminus \check{D}_{\omega^r})$:** Verified $r = 0$, $r = 1$, $r = 2$, and general $r \ge 1$. Checked that `b`, `stop_seen`, `global_stopped`, `xor_acc`, and `in_first_omega` are well-defined across all limit transitions $\mathrm{lvl} < r$, block boundaries $\mathrm{lvl} = r$, and end-of-word $\mathrm{lvl} = r + 1$; checked that holding the simulated $\mathcal{A}^\pm_{r-1}$ state unchanged on odd steps preserves $\mathrm{Inf}$ at every limit $\lambda \le \omega^r$; checked $J_r \in D_{\omega^r}$ via $U_k$ and $0^{\omega^{r+1}} \in F_{\omega^r}(J_r)$ via continuous $h_m$ and $w^{(m)} \to 0^{\omega^{r+1}}$. Independently simulated the exact nondeterministic $J_1$ automaton on all `4,096` truncated $\omega^2$ binary words (`0` mismatches).
- **Mod-$K$ interleaved XOR $L_\xi$, self-dual $S_\xi$, and Part 3:** Verified $n = 1$ and $n \ge 2$ (`r_j = n - 1` branch uses $\mathcal{A}^\pm_{n-2}$ properly), $S_\xi$ clopen join using $1 + \omega^n = \omega^n$, and Part 3 Tychonoff compactness exclusion of extra limit-level degrees in $\Delta(D_\lambda)$ (confirming all Wadge degrees of $\mathbf{\Delta}_2^0(A^{\omega^n}) \cap \mathbf{Auto}(A^{\omega^n})$ are accounted for). See **Nit 4** for the $r_j < n - 1$ automaton description at L219.

---

## 3. Minor Nits to Polish

1. **Minor Nit 1 (`PROOF.md` L22 & `TARGET.md` L35 — Missing `\cap \mathbf{Auto}(A^{\omega^n})` on RHS):**
   - Theorem 1 Part 1 displays $\mathbf{\Delta}_2^0(A^{\omega^n}) \cap \mathbf{Auto}(A^{\omega^n}) = \bigcup_{1 \le \xi < \omega^n} D_\xi(\mathbf{\Sigma}_1^0(A^{\omega^n})) = \bigcup_{1 \le \xi < \omega^n} \check{D}_\xi(\mathbf{\Sigma}_1^0(A^{\omega^n}))$. As written, the LHS is countable whereas the middle and RHS contain all $2^{\aleph_0}$ open subsets of $A^{\omega^n}$.
   - **Fix:** Intersect the middle and right-hand expressions with $\mathbf{Auto}(A^{\omega^n})$ (in both [PROOF.md](PROOF.md) L22 and [TARGET.md](TARGET.md) L35), and note in one clause that the reverse inclusion $\supseteq$ is immediate since $D_\xi(\mathbf{\Sigma}_1^0), \check{D}_\xi(\mathbf{\Sigma}_1^0) \subseteq \mathbf{\Delta}_2^0$ for every countable $\xi$.
2. **Minor Nit 2 (`PROOF.md` L42, Lemma 1 — Non-open set called "an open neighborhood"):**
   - L42 calls $B_\alpha \setminus \bigcup_{\eta < \alpha} B_\eta$ *"an open neighborhood of $x$ inside $B_\alpha$"*, which is false (it is a difference of open sets).
   - **Fix:** State that **$B_\alpha$ itself** is an open neighborhood of $x$, and by the IH every $y \in F_\alpha(L) \cap B_\alpha$ lies outside $\bigcup_{\eta < \alpha} B_\eta$ and thus has $\eta_0(y) = \alpha$, making $L$ constant on $F_\alpha(L) \cap B_\alpha$ and giving $x \notin F_{\alpha+1}(L)$.
3. **Minor Nit 3 (`PROOF.md` L65, Lemma 3 — False reduction of $\star = \oplus$ to $\star = \cap$):**
   - L65 claims *"it suffices to check $\star = \cap$ (all other Boolean operations follow by complementing $S_1$, $S_2$, or both)"*, which does **not** cover symmetric difference $\star = \oplus$.
   - **Fix:** Remove the reduction to $\star = \cap$ and carry the arbitrary binary Boolean operation $\star \in \{\cap, \cup, \setminus, \oplus\}$ directly through the induction (which already works verbatim without change!).
4. **Minor Nit 4 (`PROOF.md` L219, $L_\xi$ regularity for $r_j < n - 1$ — Nondeterministic latching):**
   - L219 writes *"the automaton runs $J_{r_j}$ on its $\omega^{r_j+1}$-prefix while `blk == j` and `done_j == 0`, latching `ans_j`..."* Because the constructed automaton $\mathcal{A}^+_{r_j}$ for $J_{r_j}$ ($r_j \ge 1$) is nondeterministic, it admits rejecting runs even on words in $J_{r_j}$, so latching accept/reject of a single run of $\mathcal{A}^+_{r_j}$ alone would allow false negatives to flip the XOR bit.
   - **Fix:** Mirror L198 & L220: at entry to block `blk == j`, nondeterministically guess `ans_j` $\in \{0, 1\}$, simulate $\mathcal{A}^+_{r_j}$ (if `ans_j == 1`) or the complement automaton $\mathcal{A}^-_{r_j}$ (if `ans_j == 0`, by Bedon 1996 Boolean closure) on the $\omega^{r_j+1}$-prefix, and require acceptance at the first transition with `lvl` $\ge r_j + 1$ (or equivalently invoke Bedon 1996 Boolean closure directly on the $K$ regular summands $\{w : w^{(j)} \in \widehat{J}_{r_j}\}$).

*(Two tiny editorial polish notes: (a) in [TARGET.md](TARGET.md) L27, the VoR PDF p. 287 reads `"Finite automata read also transfinite words"` rather than `"also read"`, and L41–42 still say `"standalone verify.py pending"` although [verify.py](verify.py) is already present; (b) in [PROOF.md](PROOF.md) L31 and [TARGET.md](TARGET.md) L21, the prefix-topology side remark says `"every \omega-block"` where for $n \ge 2$ it is every $\omega^{n-1}$-block fixed by a prefix of length $< \omega^n$.)*

---

## 4. Verification & Hygiene Receipts

- **Target verifier ([verify.py](verify.py)):** Inspected all `1,066` lines; zero tautologies, zero silent skips, strong negative controls, strictly pure `+,-,*` integer arithmetic (`AST_SELF_AUDIT=PASS imports=['ast', 'signal', 'sys'] nodes=7642`). Executed across `PYTHONHASHSEED=1,2,3` with `.venv/bin/python -u -B -W error`: **`RC=0` on all 3 seeds**, byte-identical output, zero warnings, `NO_PYCACHE=OK`:
  - `AST_SELF_AUDIT=PASS imports=['ast', 'signal', 'sys'] nodes=7642`
  - `LEMMA1_LEMMA2_SELFDUAL_OK lemma1_checks=1606 selfdual_chains=6 lemma2_checks=312`
  - `LEMMA3_AND_ORDINALS_OK l3_checks=7680 lim_pairs=5`
  - `LEMMA4_COLLAPSE_OK cases=240 neg_ctrl_t2_m2_B2_nonempty=True`
  - `SCC_DAG_BOUND_OK compositions=511 max_m_at_P9=69282<=9!+1=362881 M_wk_traces=k=1:[1, 2],k=2:[1, 2, 5],k=3:[1, 2, 5, 22]`
  - `LEMMA5_AND_J1_OK xor_pairs=36 J1_ranks_K1_4=[0, 2, 4, 6]`
  - `LEVEL_DETECTOR_AND_CNF_OK B=3 n=1..3 positions=3,9,27`
  - `ALL_SIMONNET_OMEGAN_CHECKS_PASSED`
- **Independent checks:** Simulated the nondeterministic $J_1$ automaton on all `4,096` truncated $\omega^2$ binary words (`INDEP_J1_AUTOMATON_EXACT: PASS (tested=4096 mismatches=0)`) and confirmed the L219 nondeterministic-latch subtlety (`INDEP_L219_NONDET_LATCH_SUBTLETY_CONFIRMED: PASS`).
- **Editorial hygiene:** [PROOF.md](PROOF.md) (`50,733` bytes, `0` local-filesystem URIs, `0` internal worker IDs/`#seq`s, balanced LaTeX `$$ = 44`, `$ = 2092`, `0` broken relative links); [TARGET.md](TARGET.md) (`5,026` bytes, `0` local-filesystem URIs, balanced `$$ = 0`, `$ = 60`, `0` broken links).

---

## 5. Pass-2 Blind Re-Check & Final Verdict

Re-audited [TARGET.md](TARGET.md), [PROOF.md](PROOF.md), and [verify.py](verify.py) independently against all four Pass-1 Minor Nits and both editorial items:

1. **Minor Nit 1 — RESOLVED:** [PROOF.md](PROOF.md) Theorem 1 Part 1 and [TARGET.md](TARGET.md) Main Result now intersect both RHS unions with $\mathbf{Auto}(A^{\omega^n})$ and note the immediate reverse inclusion $\supseteq$ since $D_\xi(\mathbf{\Sigma}_1^0), \check{D}_\xi(\mathbf{\Sigma}_1^0) \subseteq \mathbf{\Delta}_2^0$ for every countable ordinal $\xi$.
2. **Minor Nit 2 — RESOLVED:** [PROOF.md](PROOF.md) Lemma 1 ($\Rightarrow$) now uses $B_\alpha$ itself as the open neighborhood of $x$, noting by the IH that every $y \in F_\alpha(L) \cap B_\alpha$ lies outside $\bigcup_{\eta < \alpha} B_\eta$ and thus has $\eta_0(y) = \alpha$ (giving constant membership in $L$ on $F_\alpha(L) \cap B_\alpha$, hence $x \notin F_{\alpha+1}(L)$).
3. **Minor Nit 3 — RESOLVED:** [PROOF.md](PROOF.md) Lemma 3 removes the invalid reduction to $\star = \cap$ and carries arbitrary $\star \in \{\cap, \cup, \setminus, \oplus\}$ directly through every step of the transfinite induction.
4. **Minor Nit 4 — RESOLVED:** [PROOF.md](PROOF.md) §4 ($L_\xi$ regularity, $r_j < n - 1$) now nondeterministically guesses `ans_j` $\in \{0, 1\}$ at entry to block `blk == j`, simulates $\mathcal{A}^+_{r_j}$ (`ans_j == 1`) or the complement automaton $\mathcal{A}^-_{r_j}$ (`ans_j == 0`, by Bedon 1996 Boolean closure, `doi:10.1016/0304-3975(95)00006-2`) on the $\omega^{r_j+1}$-prefix while `blk == j` and `done_j == 0`, and requires acceptance at the first transition with `lvl` $\ge r_j + 1$ (checked before incrementing `blk`). Because $J_{r_j}$ and $\check{J}_{r_j}$ partition $A^{\omega^{r_j+1}}$ and $j < K < \omega$ ensures the first `lvl` $\ge r_j + 1$ occurs uniquely at $\omega^{n-1} \cdot j + \omega^{r_j+1}$, every word admits an accepting sub-run for the unique true value of `ans_j`.
5. **Editorial Items — RESOLVED:** [TARGET.md](TARGET.md) now quotes VoR PDF p. 287 verbatim (`"Finite automata read also transfinite words..."`), lists [verify.py](verify.py) and [AUDIT.md](AUDIT.md) in its artifacts list, and both [TARGET.md](TARGET.md) and [PROOF.md](PROOF.md) state the prefix-topology remark accurately (*"for $n \ge 2$ every $\omega^{n-1}$-block is fixed by a prefix of length $< \omega^n$"*).
6. **Zero Regressions & Pass-2 Re-Verification:**
   - Diff inspection confirmed only the five targeted hunks changed in [PROOF.md](PROOF.md) (`51,331` bytes, `244` lines, `0` local-filesystem URIs, `0` worker IDs/`#seq`s, balanced `$$ = 44`, `$ = 2100`, `0` broken links) and [TARGET.md](TARGET.md) (`5,441` bytes, `49` lines, balanced `$$ = 0`, `$ = 70`, `0` broken links).
   - Re-ran [verify.py](verify.py) across `PYTHONHASHSEED=1,2,3` with `.venv/bin/python -u -B -W error`: `SEED_1_RC=0`, `SEED_2_RC=0`, `SEED_3_RC=0`, `DETERMINISM=PASS`, `NO_PYCACHE=OK`, `AST_SELF_AUDIT=PASS imports=['ast', 'signal', 'sys'] nodes=7642`, `ALL_SIMONNET_OMEGAN_CHECKS_PASSED`.

### Final Verdict

**`PASS`** — Complete, mathematically rigorous, and verified unconditional resolution of Q1 of Simonnet–Cagnard (*DMTCS* **9:2**, 2007, §12.2 p. 287).
