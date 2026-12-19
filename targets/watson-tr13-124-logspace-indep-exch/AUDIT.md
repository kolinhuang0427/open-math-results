# Blind Pro Adversarial Audit — `targets/watson-tr13-124-logspace-indep-exch/`

- **Verdict:** **PASS** (0 blocking defects, 0 mathematical defects; 1 minor non-blocking technical precision note on Lemma 1.2(3))
- **Auditor:** `audit2b` (strictly blind Pro adversarial audit)
- **Audited UTC:** `2026-12-12T06:28:00Z`
- **Blindness Protocol:** Completed the entire independent proof audit reading ONLY `CHARTER.md`, primary sources `tools/.eccc_cache/watson_{v011a001,min}.txt`, `TARGET.md`, `PROOF.md`, `verify.py`, and `notes/novelty-gate2.md`; inspected `notes/check-1-report.md` and executed `notes/check-1-verify.py` only AFTER finishing independent proof verification. Zero author scratch notes were read.

---

## 1. Primary Source Fidelity & `CHARTER.md` L15 Ruling

1. **Verbatim Open Problem (`tools/.eccc_cache/watson_v011a001.txt`, *Theory of Computing* 11(1):1–34, 2015 / `ECCC TR13-124`):**
   - §2.2 p. 6 (`L262–267`): *"One can also consider logspace samplers that have streaming/one-way access to their random input bits, and which are usually modeled as layered read-once branching programs representing a certain type of (time-inhomogeneous) Markov chain. For logspace samplers, some statistical properties, such as being pairwise independent or having identically distributed marginals, can be decided in polynomial time by straightforward dynamic programming algorithms; the complexities of deciding full independence and exchangeability remain open."*
   - §7 p. 27 (`L1385–1386`): *"What are the complexities of deciding full independence and exchangeability for logspace samplers?"*
   - Matches `TARGET.md` and `PROOF.md` **verbatim**.
2. **Model Fidelity (`tools/.eccc_cache/watson_min.txt` §1.1 `L87–105` & Footnote 3 `L144–146`, plus `watson_v011a001.txt` Fact 2.3 `L165–176` & Lemma 3.1 `L347–362`):**
   - Definition 1.1 & Lemma 1.2 faithfully match Watson's layered graph logspace-sampler model across Moore (`[Wat16]`), Mealy (`[KRVZ11]`), block-labeled, and silent-layer (layered ROBP / clocked one-way logspace TM) representations.
   - All `15` languages in Fact 2.3 (with the exact `min(K, n)` caveat of `L175–176`) and Watson's Lemma 3.1 algorithm (`L356–361`) match Theorem 4 verbatim.
3. **`CHARTER.md` L15 Ruling (`PASS`):**
   - Completely determines the **exact** complexity class ($\mathsf{C_=L}$-complete under $\le_m^{\mathsf{L}}$, hence in $\mathsf{DET} \subseteq \mathsf{TC}^1 \subseteq \mathsf{NC}^2 \subseteq \mathsf{P}$) of BOTH `LOGSPACE-FULLY-INDEPENDENT` and `LOGSPACE-EXCHANGEABLE` for all $k, n \ge 1$ (and every fixed $k \ge 1$), plus deterministic polynomial-time lex-first witness search (Theorem 3) and the full 15-language Fact 2.3 landscape (Theorem 4). Explicit *What Is Not Established* caveats (§7.2) cleanly disclose out-of-scope §7 problems (two-way randomness, depth-2 circuits, $d \ge 3$ local samplers, approximate TV versions, i.i.d. mixtures, and $k = 1$ strict $\{1/2, 1\}$ out-degree-2 exchangeability).

---

## 2. Line-by-Line Adversarial Mathematical Audit

1. **§3.1 Cleared-Denominator Subroutines (Lemma 3.1, `PROOF.md` L66–89):**
   - Verified `BranchInt(x)` (including $x = 0$ rejecting all branches -> $0$ paths, $x = 1$ -> $2^0 = 1$ path, $O(\log B)$ space), `BranchWeight(t, e)` (skipping edge index $e$ handles parallel multiedges cleanly with zero ambiguity), `BranchLayerDenom(t)` ($D_t \ge 1$), and `BranchR()` ($R = \prod_{i=2}^n \prod_{t=1}^{(i-1)k} D_t$, handling $n = 1 \implies R = 1$). Completely avoids invoking $\mathsf{TC}^0$ iterated integer multiplication. **100% sound.**
2. **§3.2 `LOGSPACE-FULLY-INDEPENDENT ∈ C_=L` (Proposition 3.2, L95–130):**
   - Verified common denominator $R \cdot D = (\prod R_i)(\prod Q_i)$, exact marginal scaling $\Pr[S(U)_i = y_i] = \widetilde{g}_i(y_i) / (R_i Q_i)$ via stochasticity $P_t \mathbf{1} = D_t \mathbf{1}$, $L_2$-squared discrepancy $\Delta_{\mathrm{ind}} = T_1 + T_3 - T_2 = 0 \iff T_1 + T_3 = T_2$, and all three $\#\mathsf{L}$ machines $M_1^{\mathrm{ind}}, M_3^{\mathrm{ind}}, M_2^{\mathrm{ind}}$ (including $n = 1$, zero-weight edges, and parallel multiedges) in $O(\log L)$ space and $\mathrm{poly}(L)$ time. **100% sound.**
3. **§3.3 `LOGSPACE-EXCHANGEABLE ∈ C_=L` (Proposition 3.3, L136–163):**
   - Verified subgroup generation by adjacent transpositions $\tau_1, \dots, \tau_{n-1}$, $\Delta_{\mathrm{exch}} = 2(A_{\mathrm{exch}} - B_{\mathrm{exch}})$, and the 4-step cross-block swap machine $M_B^{\mathrm{exch}}$ (verifying Phase 3a matches $y_i$ along $(u \to v, v' \to z')$ and Phase 3b matches $y_{i+1}$ along $(v \to z, u' \to v')$, regrouping unprimed $(u, v, z)$ and primed $(u', v', z')$ to yield $\widetilde{f}_S(y) \widetilde{f}_S(\tau_i(y))$ in $O(\log L)$ space). **100% sound.**
4. **Remark 3.4 (Silent Layers — Unequal Silent Layers & Trailing Silent Layers, L165–170):**
   - Verified segment partition $I_1 \sqcup \dots \sqcup I_n$ ($I_n$ absorbing trailing silent layers), mixed-product identity, and the critical $i = n - 1$ trailing-silent-layer case in $M_B^{\mathrm{exch}}$: Phase 3a traverses $I_{n-1}$ (walk $a$) and $I_n$ incl. trailing silent layers (walk $b$), Phase 3b traverses $I_n$ incl. trailing silent layers (walk $a$) and $I_{n-1}$ (walk $b$), Step 4 is empty — every layer $t \in \{1, \dots, L_{\mathrm{tot}}\}$ is traversed exactly twice in BOTH $M_A^{\mathrm{exch}}$ and $M_B^{\mathrm{exch}}$, preserving exact $D^2$ scaling! Stochasticity verification via Lemma 6.1(1) also confirmed. **100% sound.**
5. **§4 $\mathsf{C_=L}$-Hardness (Lemma 4.1, Propositions 4.2 & 4.3, L175–242):**
   - **Lemma 4.1:** Verified uniform-out-degree-2 DAG normal form (handling unequal halting lengths $t_0 \le m$, mixed 1-way/2-way transitions, duplicate transitions as parallel edges, and 0-successor dead ends: every accepting path contributes strictly $2^{-m}$ regardless of $t_0$) and `Equ` construction $p = \frac{1}{2} + \frac{p_1 - p_2}{2}$.
   - **Proposition 4.2 (`S_ind`):** Strict Moore/Mealy, no silent layers, out-degree $\le 2$, weights $\{1/2, 1\}$, $D_2 = \dots = D_{m+1} = 0^k$, $S_{\mathrm{ind}}(U)$ fully independent $\iff D_1 \perp D_{m+2} \iff p_1 = p_2$.
   - **Proposition 4.3 (`S_both`):** Verified both $k = 1$ (weights $\{1/4, 1/2, 1\}$, uniform on YES) and $k \ge 2$ (out-degree $\le 2$, weights strictly $\{1/2, 1\}$), identical marginals for all $p$, and NO-case witnesses $\Pr[X_{M+1} = 1, X_{M+2} = 1] = (1 - p)/2 \neq 1/4$ and $\Pr[(X_M, X_{M+1}, X_{M+2}) = (1, 0, 1)] = p/4 \neq (1 - p)/4 = \Pr[(0, 1, 1)]$ (using $M = m + 1 \ge 2$). **100% sound.**
6. **§5 Sequential Complexity, Exact Bit-Lengths & Lex-First Witness Search (Theorem 3, Remarks 5.1–5.2, L246–295):**
   - Verified $D < 2^L$, $R \le 2^{nL}$, intermediate bounds $T_1(p), T_2(p) \le 2 \cdot 2^{(2n+2)L}$ ($O(nL)$ bits) and exchangeability tensor entries $\le D^2 \le 2^{2L}$ ($O(L)$ bits).
   - Verified every tensor index of $H^{(a, b)}_k = T^{(i)}_{(a, b), (c, d)}$ and the $O(w^5)$ contractions $U_{u', v, v', z'} = \sum_u (A_{(i-1)k})_{u, u'} T^{(i)}_{(u, v'), (v, z')}$ and $W_{u', v, v', z'} = \sum_z T^{(i)}_{(u', v), (v', z)} (B_{(i+1)k})_{z, z'}$ matching $\sum_y \widetilde{f}_S(y)\widetilde{f}_S(\tau_i(y))$ identically.
   - Verified prefix-restricted $\Delta_{\mathrm{ind}}(p)$ and $\Delta_i(p)$ (explicit 3-term formula since $\tau_i$ need not preserve $\{y \text{ ext } p\}$) and $N$-step binary self-reduction returning the exact lexicographically smallest witness in $O(k^2 n^2 w^3)$ (resp. $O(k^2 n^2 w^3 + k^2 n w^5)$) ops and in $\mathsf{FP}^{\mathsf{C_=L}}$.
   - Verified Remarks 5.1 (width-$w$ $S^{\mathrm{ind}}$, width-$O(w^3)$ $S^{\tau_i}$) and 5.2 (absorbing silent Markov chain $(I - Q)^{-1} R$ via Cramer's rule $\det(I - Q) \in \mathsf{GapL}$). **100% sound.**
7. **§6 Complete Fact 2.3 Landscape (Lemma 6.1 & Theorem 4, L298–330):**
   - Verified Lemma 6.1 ($G_\wedge = \sum g_j^2$, $G_\vee = \prod (f_j^+ - f_j^-)$ via 1-bit sign-parity counter in $O(\log L)$ space).
   - Verified all 15 Fact 2.3 languages in $\mathsf{C_=L}$ (including `UNIFORM` identity $2^N(2^N \sum \widetilde{f}_S^2 - D^2)$, `2-WISE-UNCORRELATED` $2^{k-r}$/$2^{2k-r-s}$ coin flips, `K-WISE-*`/`K-EXISTS-*` with $\min(K, n)$, and `NON-DISCORDANT`).
   - Verified strict Moore/Mealy $\mathsf{C_=L}$-hardness of the 9 universal languages (including $\mathrm{Cov}(D_{M+1}, D_{M+2}) = (1 - 2p)/4$ for $k > 1$ and $S_{\mathrm{exch}}$ for `IDENTICALLY-DISTRIBUTED` / `2-WISE-EXCHANGEABLE`).
   - Verified the width-$6$ silent-layer `PANOPTIC-STATS` automaton $T_G$ reproduces Watson's Lemma 3.1 + Corollary 3.3 verbatim using probabilities strictly in $\{1/2, 1\}$. **100% sound.**

---

## 3. Verifier Execution & AST Audit

Confirmed all 4 `check1b` minor wording polishes (`#1016`) were applied (`#1021`), and independently re-ran BOTH zero-float verifiers under `.venv/bin/python -B -W error -u`:
- `targets/watson-tr13-124-logspace-indep-exch/verify.py`: exit `0`, `ALL VERIFICATION CHECKS PASSED (ZERO FLOATS, ZERO DIVISIONS)!`, AST `FLOATS: [] DIVS: []`.
- `targets/watson-tr13-124-logspace-indep-exch/notes/check-1-verify.py`: exit `0`, `PASS`, AST `FLOATS: [] DIVS: []`.

---

## 4. Independent Novelty & Sequel Check (`#897`)

- Verified `notes/novelty-gate2.md` (`watch3b` PASS `2026-12-12T06:19:00Z`, `2/2` `S2_ToC` citers resolved & scanned incl. full `1.3 MB` HTML scan of Liu `arXiv:2601.03734` *STACS 2026* and Watson `TR16-170`, `OC_ToC=1`, `CR_ToC=1`, live `arXiv`/`gh`/`isitsolved`/ECCC 2026/Sweep 12/`13` cross-field web queries clean).
- Conducted independent web searches across `"logspace samplers"`, `"TR13-124"`, `"10.4086/toc.2015.v011a001"`, and weighted/probabilistic automata exchangeability/full independence -> **0 external prior proofs.**
- **Carried Gate 3 Gaps (for independent `@watch2b` / `@watch1b` — NOT `watch3b`):** `OA_cites_STACS` (`W2808186111`, `cited_by_count: 2`, `429` at Gate 2), full PDF of Watson `TR16-170` (`10.1145/3170708`), and direct X/Twitter browsing.

---

## 5. Minor Non-Blocking Technical Precision Note

- **Lemma 1.2(3) (`PROOF.md` L36):** Writes *"padding already-arrived emitting vertices with probability-$1$ copy edges $(v, t) \to (v, t + 1)$ to the sub-DAG's maximum depth converts it in $\mathsf{FL}$ to fixed silent layers."* Note that for an arbitrary *unlayered* acyclic silent sub-DAG on $V_{\mathrm{sub}}$ vertices, exact longest-path depth is $\mathsf{NL}$-complete rather than $\mathsf{FL}$, whereas padding to the trivial upper bound $|V_{\mathrm{sub}}|$ layers (or using the given clock bound for a clocked TM) is unconditionally in $\mathsf{FL}$ and produces the exact same fixed-layer silent model (zero impact on any theorem).
