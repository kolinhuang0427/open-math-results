# Independent Adversarial Audit: `ying-1406.6146-qmdp-reach-prsup1`

- **Verdict:** **`PASS`** *(Pass-2 flip after all three Pass-1 `MINOR_NITS` were cleanly resolved; see §5)*
- **Audited Artifacts:**
  - [TARGET.md](TARGET.md)
  - [PROOF.md](PROOF.md) *(Pass-2 promoted from [notes/draft-proof.md](notes/draft-proof.md))*
  - [verify.py](verify.py) *(Pass-2 co-located from [verify_prsup1.py](../../scratch/probe_ying/verify_prsup1.py))*
- **Independent Verification Script:** [indep_verify.py](../../scratch/audit_ying/indep_verify.py)
- **Primary Source Checked Verbatim:** S. Ying & M. Ying, *"Reachability Analysis of Quantum Markov Decision Processes"*, `arXiv:1406.6146v2` (`20140709.tex`, 2014-07-09), plus cross-checks against N. Fijalkow, `arXiv:1410.3770` (`defs.tex`, `buchi.tex`), and `arXiv:2402.15827v1` (`TPNQP.tex`, *ACM TOSEM* **33**(8), 2024).

---

## Executive Summary

The mathematics in [notes/draft-proof.md](notes/draft-proof.md) is **completely sound and airtight**:
1. **Theorem 1** validly proves that Problem `prob:reachPrSup.1` of `arXiv:1406.6146v2` (`20140709.tex` `L362–368`) is **undecidable**, even with $\mathbf{M} = \emptyset$, trivial availability map $Q$, $1$-dimensional invariant target subspace $B = \mathrm{span}\{|\mathrm{acc}\rangle\}$, pure initial state $\rho_0 = |s_0\rangle\langle s_0|$, rank-1 Kraus operators $a|\varphi\rangle\langle\psi|$ (and computably even $\mathbb{Q}$-valued rank-1 Kraus operators via Lagrange's four-square theorem), and purely rational super-operator matrix representations $\sum E_i \otimes E_i^*$.
2. **Theorem 2** validly **refutes** Theorem `thm:supOneSp` of `arXiv:1406.6146v2` (`20140709.tex` `L379–381`), both directly via Ying & Ying's own `Example \ref{exam:diff1}` (`L169–180`)—pinpointing the exact proof error in `sec:proofThmSupOneSp` (`L679`)—and by showing that Theorem 1 satisfies every hypothesis of `thm:supOneSp` so no decision algorithm of any time bound exists.
3. The scope, honest residuals (§4: Problem 2 `prob:reachPrAnyRhoAnySch`, all-unitary restriction of `prob:reachPrSup.1`, paywalled 2018 *Information and Computation* VoR, and `GO10` primary PDF), and exact `Fraction` verifier are all solid.

The verdict is **`MINOR_NITS`** (Pass 1) -> **`PASS`** (Pass 2; see §5 below). All three non-mathematical hygiene/staging/comment nits identified in Pass 1 have been fixed with zero mathematical drift.

---

## 1. Primary-Source & Literature Audit

All verbatim statements, labels, definitions, and line citations in [notes/draft-proof.md](notes/draft-proof.md) were checked directly against the arXiv TeX source `20140709.tex` (`arXiv:1406.6146v2`):

- **`defi:qmdp` (`L112–120`) and scheduler evolution (`L122–131`):** Verified verbatim. A qMDP is $\mathcal{M} = \langle \mathcal{H}, \mathrm{Act}, \mathbf{M}, Q \rangle$ with finite $\mathrm{Act}$ of trace-preserving super-operators $\mathcal{E}_\alpha(\rho) = \sum E_i \rho E_i^\dagger$ (matrix representation $\sum E_i \otimes E_i^*$ at `L105`), finite measurement set $\mathbf{M}$ (with $\mathbf{M} = \emptyset$ permitted, e.g. in `exam:diff1`), and trivial $Q$ omitted. Invariant subspace is defined at `L135–137`, monotonicity at `thm:PrInvInc` (`L140–143`), existence of the infinite-horizon limit at `lem:InvPrLim` (`L157–161`), and $\Pr^{\sup}(\rho \vDash \Diamond B)$ at `L163`.
- **`prob:reachPrSup` (`L362–368`) and Conclusions (`L914`):** Verified verbatim. `prob:reachPrSup.1` asks, given a general qMDP $\mathcal{M}$, initial state $\rho_0$, and invariant subspace $B$, whether $\Pr^{\sup}(\rho_0 \vDash \Diamond B) = 1$. It does **not** restrict actions to be unitary (unlike the "even for $\mathcal{M}$ whose actions are all unitary" hardness clause in `thm:exphard.1`, `L373`) and does **not** require $\mathbf{M} \neq \emptyset$. Conclusions (`L914`) explicitly list the exact complexity of `prob:reachPrSup.1` as unsolved.
- **`thm:supOneSp` (`L379–381`) and `sec:proofThmSupOneSp` (`L662–679`):** Verified verbatim. The preamble "Let $\mathcal{M}, \rho_0, B$ be as in Theorem `thm:exphard`" refers unambiguously to `L371` (a qMDP $\mathcal{M}$, initial state $\rho_0$, invariant subspace $B$); unitary actions in dimension $d \ge 2$ cannot be expressed with all rank-1 Kraus operators $a|\varphi\rangle\langle\psi|$. The construction of $Y$, $S = \{s_y : y \in Y\} \cup \{s_0\}$ (`L670`), $s_0 = s_{\{\mathrm{supp}(\rho_0)\}}$ (`L671`), transitions (`L673–674`), target set $B' = \{s_y : y \subseteq B \wedge y \in Y\}$ (`L675`), and the erroneous converse implication (`L679`) match the draft line-for-line.
- **Prior `GO10` reduction in `20140709.tex` (`L569–579`, `L963`):** Confirmed that `Proof of Theorem \ref{thm:UndecBnotInv}` already cites Gimbert & Oualhadj (*ICALP 2010*) for non-invariant targets $B = \mathrm{span}\{|s\rangle : s \in F\}$, and that `L172` and `L532` use square-root Kraus amplitudes ($1/\sqrt{2}$ and $\sqrt{I - M_i^\dagger M_i / r_i^2}$).
- **External citations & novelty check:**
  - `arXiv:1410.3770` (`defs.tex:L25–55`, `buchi.tex:L1–21`) confirms the exact finite-word PFA value-1 problem definition ($\sup_{w \in A^*} \Pr_{\mathcal{A}}(w) = 1$) and its undecidability (`GO10`).
  - `arXiv:2402.15827v1` (`TPNQP.tex:L1329–1381`, `L3113–3115`, `L3843–3851`) cites Ying & Ying (*Information and Computation* **263**:31–51, 2018), explicitly cites `Example 1` of that 2018 journal version (`L1377`), and still leaves weak termination open as future work.
  - Independent metadata/literature checks (OpenAlex, CrossRef, web search) find no erratum/corrigendum to `doi:10.1016/j.ic.2018.09.001` and no prior publication proving `prob:reachPrSup.1` undecidable or refuting `thm:supOneSp`. The paywalled 2018 VoR residual is honestly disclosed in §4.

---

## 2. Adversarial Mathematical Audit

### Theorem 1: Undecidability of `prob:reachPrSup.1`

Every step was checked adversarially:
1. **Conventions ($\Sigma^*$ vs $\Sigma^+$, $s_0 \in F$, column vs row stochasticity):** Handled cleanly. Taking column-stochastic $M_\alpha$ with $M_w = M_{u_k}\cdots M_{u_1}$ is the exact transpose of the row-stochastic convention in `defs.tex:L18–27`. Both $s_0 \notin F$ and $s_0 \in F$ (under $\Sigma^*$) satisfy $\Pr^{\sup}(\rho_0 \vDash \Diamond B) = \mathrm{val}(\mathcal{A})$ identically (for $w = \epsilon$, choosing $\mathtt{check}^\omega$ yields $\Pr^{\mathtt{check}^\omega} = \mathbf{1}_{s_0 \in F}$); even the degenerate case $\Sigma = \emptyset$ holds.
2. **CPTP & $B$-invariance (Step 1):** Checked directly. For every $\alpha \in \Sigma$, $\sum_{K \in \mathcal{K}_\alpha} K^\dagger K = \sum_{s \in S} (\sum_{s' \in S} (M_\alpha)_{s', s}) |s\rangle\langle s| + |\mathrm{acc}\rangle\langle\mathrm{acc}| + |\mathrm{rej}\rangle\langle\mathrm{rej}| = I_{\mathcal{H}}$, and $\sum_{L \in \mathcal{K}_{\mathtt{check}}} L^\dagger L = I_{\mathcal{H}}$. Every Kraus operator is rank-1 of the form $a|\varphi\rangle\langle\psi|$ with $N \le |S|^2 + 2$. Every $\mathcal{E}_\gamma$ fixes $|\mathrm{acc}\rangle\langle\mathrm{acc}|$ and $|\mathrm{rej}\rangle\langle\mathrm{rej}|$; since $\dim B = 1$ and $\mathbf{M} = \emptyset$, $B$ is invariant.
3. **Encoding & pure-$\mathbb{Q}$ Kraus operators (Step 2):** Matrix representations $\sum K \otimes K^*$ have purely rational entries in $\{0, 1\} \cup \{(M_\alpha)_{s', s}\}$. The Lagrange four-square decomposition $p = a/b = (ab)/b^2 = \sum_{j=1}^4 (c_j/b)^2$ ($c_j \in \mathbb{Z}_{\ge 0}$) is computable, preserves both CPTP and the exact super-operator on all density matrices (including annihilating all off-diagonal coherences), uses purely $\mathbb{Q}$-valued rank-1 Kraus operators, and bounds $N \le 4|S|^2 + 2$. Notably, the draft accurately claims computability (rather than unproven deterministic poly-time factoring) for the four-square step.
4. **Exact reachability identity (Step 3):** Induction on $|w|$ gives $\mathcal{E}_{u_k}\cdots\mathcal{E}_{u_1}(|s_0\rangle\langle s_0|) = \sum_{s \in S} (M_w e_{s_0})_s |s\rangle\langle s|$. Any deterministic scheduler without $\mathtt{check}$ stays in $B^\perp$ ($\Pr = 0$); any deterministic scheduler with first $\mathtt{check}$ at index $t \ge 1$ and prefix $w \in \Sigma^{t-1}$ lands at step $t$ on $p_w |\mathrm{acc}\rangle\langle\mathrm{acc}| + (1 - p_w)|\mathrm{rej}\rangle\langle\mathrm{rej}|$ and stays there for all $n \ge t$, yielding $\Pr^{\mathfrak{S}} = p_w = \Pr_{\mathcal{A}}(s_0 \xrightarrow{w} F)$. Conversely, $w\,\mathtt{check}^\omega$ achieves $p_w$. Thus $\Pr^{\sup}(\rho_0 \vDash \Diamond B) = \mathrm{val}(\mathcal{A})$.
5. **Randomized schedulers remark:** Valid. Since $\mathbf{M} = \emptyset$, a history-dependent randomized scheduler induces a probability measure $\mu$ on $\mathrm{Act}^\omega$ (Ionescu–Tulcea), with $f_n(u) = \mathrm{Tr}(P_B \mathcal{E}_{u_n}\cdots\mathcal{E}_{u_1}(\rho_0)) \in [0, 1]$ non-decreasing in $n$ by $B$-invariance; monotone convergence gives $\lim_n \mathbb{E}_\mu[f_n] = \mathbb{E}_\mu[\Pr^u] \le \sup_u \Pr^u = \mathrm{val}(\mathcal{A})$.

### Theorem 2: Refutation of `thm:supOneSp`

Every detail was verified independently:
1. **`Example \ref{exam:diff1}` satisfies all hypotheses of `thm:supOneSp`:** $d = 4$, $\mathbf{M} = \emptyset$, $\mathcal{E}_\alpha$ has $n_\alpha = 5$ rank-1 Kraus operators, $\mathcal{E}_\beta$ has $n_\beta = 4$ rank-1 Kraus operators ($N = 5$), both CPTP, $B = \mathrm{span}\{|3\rangle\}$ invariant.
2. **Exact support-MDP analysis:**
   - For every $\rho \in \mathcal{D}(\mathbb{C}^4)$, $|1\rangle \in \mathrm{supp}(\mathcal{E}_\alpha(\rho)) \implies \langle 1|\rho|1\rangle > 0 \implies |2\rangle \in \mathrm{supp}(\mathcal{E}_\alpha(\rho))$, and $\mathrm{supp}(\mathcal{E}_\beta(\rho)) \subseteq \mathrm{span}\{|3\rangle, |4\rangle\}$. Thus $\mathrm{span}\{|1\rangle\} \notin Y$, and $s_0 = s_{\mathrm{span}\{|1\rangle\}}$ enters $S$ solely via $\cup \{s_0\}$ (`L670`).
   - Because $\mathcal{E}_\beta(|2\rangle\langle 2|) = |3\rangle\langle 3|$ (and $\mathcal{E}_\alpha(|3\rangle\langle 3|) = |3\rangle\langle 3|$), $B' = \{s_{\mathrm{span}\{|3\rangle\}}\}$ is non-empty.
   - From $s_0 = s_{\{|1\rangle\}}$, the deterministic support transitions visit only $\{s_{\{|1\rangle\}}, s_{\{|1\rangle, |2\rangle\}}, s_{\{|3\rangle, |4\rangle\}}, s_{\{|4\rangle\}}\}$, disjoint from $B'$. Hence $P_{\max} = 0$ in $\mathcal{M}'$, whereas $\Pr^{\alpha^{k-1}\beta^\omega}(\rho_0 \vDash \Diamond B) = 1 - 2^{-(k-1)} \to 1$ gives $\Pr^{\sup} = 1$.
   - The rational-amplitude variant ($3/5, 4/5$ replacing $1/\sqrt{2}, 1/\sqrt{2}$) preserves the exact support graph and gives $\Pr^{\alpha^{k-1}\beta^\omega} = 1 - (16/25)^{k-1} \to 1$.
3. **Exact flaw & undecidability incompatibility:** `L679` erroneously converts $\mathrm{Tr}(P_B \rho(n, \sigma_\epsilon)) > 1 - \epsilon$ into probability $> 1 - \epsilon$ of entering $B'$ (which demands exact inclusion $\mathrm{supp}(\rho) \subseteq B$, i.e. zero weight on $B^\perp$). Independently, Theorem 1 satisfies all hypotheses of `thm:supOneSp`, ruling out any computable algorithm regardless of complexity bound.

---

## 3. Computational Verification

### Audited Script: [verify_prsup1.py](../../scratch/probe_ying/verify_prsup1.py)

Ran with `-B -W error -u` across `PYTHONHASHSEED=1, 2, 3`; all exited with code `0` and identical outputs:

```text
AST_SELF_AUDIT=PASS floats=0 div_mod=0
CHECK_1_THM_SUPONESP_REFUTED=PASS B_prime={{2}} unreachable_from_s0 max_prob_1_minus_2_pow_neg_k k=0..12 rat_3_5_4_5 k=0..6
CHECK_2_PFA_REDUCTION=value1_unattained_3st PASS d=5 q0_in_F=False
CHECK_2_PFA_REDUCTION=thirds_q0_in_F_4st PASS d=6 q0_in_F=True
CHECK_3_FOUR_SQUARE_PURE_Q_KRAUS=PASS
ALL_YING_PRSUP1_EXACT_CHECKS_PASS
```

### Independent Full-Matrix Audit Script: [indep_verify.py](../../scratch/audit_ying/indep_verify.py)

Wrote an independent exact `Fraction` verifier using explicit full $d \times d$ matrix multiplication $\sum_k K_k \rho K_k^T$ with Lagrange four-square pure-$\mathbb{Q}$ Kraus matrices (no diagonal shortcuts), testing:
- Theorem 2 (`exam:diff1` full $4 \times 4$ pure-$\mathbb{Q}$ Kraus matrices with full off-diagonal coherence annihilation on dense asymmetric matrices, exact enumeration of $Y$ and reachable supports, and $1 - 2^{-k}$ evolution for $k = 0 \dots 10$),
- Theorem 1 on a fresh adversarial 4-state PFA with prime denominators `7` and `11` (`d = 6`, up to `22` pure-$\mathbb{Q}$ Kraus matrices per action, exhaustive verification of all `31` words of length $0 \dots 4$ plus post-`check` stability).

Raw output (`RC=0`):
```text
INDEP_THM2_PURE_Q_FULL_MAT=PASS
INDEP_THM1_ADV_PFA_7_11=PASS words=31 max_kraus=22
ALL_INDEPENDENT_YING_AUDIT_CHECKS_PASS!!
```

---

## 4. Minor Nits to Fix Before Promotion

None of the items below affect mathematical correctness; all three are minor hygiene/staging/comment fixes prior to promoting `notes/draft-proof.md` to `PROOF.md`:

1. **Internal agent identifier and staging receipt link (`notes/draft-proof.md` `L119`):**
   - Line 119 contains a parenthetical link to an internal staging receipt (`novelty-g2-...-20270101.md`) whose filename embeds an internal agent identifier and whose relative path will break upon promotion from `notes/draft-proof.md` to `PROOF.md`.
   - **Fix:** Remove the parenthetical link to that internal staging receipt (and avoid hardcoding volatile citation counts from internal operational logs in the final `PROOF.md`).
2. **Scratch verifier relative path (`notes/draft-proof.md` `L20` and `L104`):**
   - Both lines reference `../../../scratch/probe_ying/verify_prsup1.py`.
   - **Fix:** Copy/promote the verifier into `targets/ying-1406.6146-qmdp-reach-prsup1/` (e.g. `verify.py` or `verify_prsup1.py`) and update `L20` and `L104` to a target-local relative link.
3. **Minor comment/docstring precision nits in [verify_prsup1.py](../../scratch/probe_ying/verify_prsup1.py):**
   - `L79`: comment cites `Example exam:diff1 (20140709.tex L165-176)` — should be `L169-180` (matching `notes/draft-proof.md` `L15, L89`).
   - `L87`: comment cites `Proof of thm:supOneSp (20140709.tex L662-680)` — should be `L662-679` (`L680` is blank).
   - `L10`: module docstring says `for every w in Sigma^<=5 and every post-check suffix u in (Sigma U {check})^<=3`, whereas `L198` checks post-check suffixes of length `3` for `|w| <= 3` (sufficient given the explicit invariance checks on `|acc><acc|` and `|rej><rej|`; tighten the docstring to match the actual loop).

---

## 5. Pass-2 Verification Addendum (2026-12-31)

All three Pass-1 `MINOR_NITS` were verified fixed against the staged artifacts with **zero mathematical or executable-logic drift**:

1. **Proof diff (`notes/draft-proof.md` vs [PROOF.md](PROOF.md), `+4/-4` lines, `22,394B`, `120L`):**
   - `L1`: removed `# Draft Proof: ` prefix.
   - `L17`, `L107`: updated `../../../scratch/probe_ying/verify_prsup1.py` to target-local `[verify.py](verify.py)`.
   - `L119`: removed the internal staging receipt link and volatile citer counts.
   - Zero unintended edits anywhere in Theorems 1–2 or §1–§4. Hygiene verified clean (zero absolute URI links, zero raw arXiv export URLs, zero internal agent identifiers or board sequence refs, zero broken relative links, balanced `$`/`$$`).
2. **Verifier diff (`scratch/probe_ying/verify_prsup1.py` vs [verify.py](verify.py), `+4/-4` comment/docstring lines only):**
   - `L10–11`: docstring tightened to `Pr^{w check}` for `w in Sigma^<=5` and invariance under post-check suffixes `u in (Sigma U {check})^3` for `|w| <= 3`.
   - `L81`: `L165-176` -> `L169-180`; `L89`: `L662-680` -> `L662-679`.
   - Zero executable logic changes.
3. **Staged verifier execution (`PYTHONHASHSEED=1` and `PYTHONHASHSEED=2`, `-B -W error -u`, both `RC=0`):**
   ```text
   AST_SELF_AUDIT=PASS floats=0 div_mod=0
   CHECK_1_THM_SUPONESP_REFUTED=PASS B_prime={{2}} unreachable_from_s0 max_prob_1_minus_2_pow_neg_k k=0..12 rat_3_5_4_5 k=0..6
   CHECK_2_PFA_REDUCTION=value1_unattained_3st PASS d=5 q0_in_F=False
   CHECK_2_PFA_REDUCTION=thirds_q0_in_F_4st PASS d=6 q0_in_F=True
   CHECK_3_FOUR_SQUARE_PURE_Q_KRAUS=PASS
   ALL_YING_PRSUP1_EXACT_CHECKS_PASS
   ```

**Final Verdict:** **`PASS`** (promotion-ready).
