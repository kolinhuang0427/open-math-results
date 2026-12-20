# Blind Adversarial Audit (`audit-2`): `hk-1306.1069-pkz-vs-zkz`

**Verdict: `PASS`** (0 blocking defects; 3 minor non-blocking editorial notes).

- **Target:** Alexander Heußner & Alexander Kartzow, *"Reachability in Higher-Order-Counters"*, `arXiv:1306.1069v1` (*MFCS 2013*, LNCS **8087**, `doi:10.1007/978-3-642-40313-2_47`), Appendix A (`\label{app:Storage_Equivs_Long}`), **Problem 1, Item 1** (`tools/.arxiv_cache/eprint/scan_1306.1069/paper.tex`, L3082–3086).
- **Files audited (strictly blind — no `notes/attack-*`, `notes/scout-*`, `notes/triage-*`, or `notes/probe_*` read):** `TARGET.md` (L1–79), `PROOF.md` (L1–255), `verify.py` (L1–692), `notes/check-2-report.md` (L1–45), `notes/novelty-gate2-watch-2.md` (L1–52), and primary source `tools/.arxiv_cache/eprint/scan_1306.1069/paper.tex` (L1–520, L2079–2130, L2875–3155, L3360–3720).

---

## 1. Exact Primary-Source Match & `CHARTER.md` L15 Scope Ruling

- **Verbatim statement (`paper.tex`, L3082–3086):**
  > *Is there some nondeterministic $\mathcal{P}^k(\mathcal{Z})$ automaton that cannot be simulated by any nondeterministic $\mathcal{Z}^k(\mathcal{Z})$ automaton?*
- **Context in `paper.tex`:**
  - Appendix A opening (L2903–2904): *"For higher-order counters without $0$-test, we do not know whether the two versions are equivalent."*
  - Simulation (L2935–2938): recognizing the same language *and* generating the same configuration graph after $\varepsilon$-contraction. Ruling out language acceptance is strictly stronger than ruling out simulation, and by Proposition L3508–3516 strictly refutes $\mathcal{P}(\mathcal{Z}) \preceq_N \mathcal{Z}(\mathcal{Z})$ and rules out adding $\mathcal{Z}^k(\mathcal{Z})$ to Theorem `thm:equivStoragesNondeterministic`(3) (L2988–3009).
  - Storage types & automaton model (L409–492, L3130–3138, L3370–3379): $\mathcal{P} = \mathcal{P}_{\{\bot, 0, 1\}}$, $\mathcal{Z} = \mathcal{P}_{\{\bot\}}$, $\mathcal{P}_\Sigma(\mathcal{S})$ with $\mathsf{top}_\sigma$, $\mathit{test}(t)$, $\mathsf{push}_{\tau, f}$, $\mathsf{stay}_f$, $\mathsf{pop}$; $\mathcal{Z}(\mathcal{Z}) = \mathcal{P}_{\{\bot\}}(\mathcal{Z})$ is test-free; automata `(Q, q_0, q_f, \Delta)` accept by final state with $\varepsilon$-transitions allowed (L2938, L3404, L3515). Exact match.
- **`CHARTER.md` L15 ruling (`PASS`):**
  1. **1-way (`r = 1`) is the paper's exact default automaton model** (Definition 2, L440–457; identical to the paper's own 1-way deterministic separation on $\{a^n b^n\}$ in Proposition L3424–3442 / Corollary L3444–3455) and suffices to refute $\mathcal{P}(\mathcal{Z}) \preceq_N \mathcal{Z}(\mathcal{Z})$ and Theorem `thm:equivStoragesNondeterministic`(3).
  2. **Settling $k = 1$ ($\mathcal{P}(\mathcal{Z})$ vs. $\mathcal{Z}(\mathcal{Z})$) settles Problem 1, Item 1 verbatim (`YES`) and refutes general equivalence of the two $\mathsf{HOCA}^-$ definitions (L2903–2904):** Item 1 is posed existentially (*"Is there some..."*, without *"for all $k \ge 1$"*; contrast Corollary L3462–3466 and Lemma L3588–3589 where `paper.tex` explicitly quantifies *"for all $k \ge 1$"*). Level $k = 1$ ($\mathcal{P}(\mathcal{Z}) = \mathsf{HOCA}^-[2]$) is the base nontrivial level ($k = 0$ is trivially equal) and the flagship storage type of the paper (Section 3, Appendix B); no $k \ge 1$ was previously settled, so this is not a "next case of a parametrized problem".
  3. **Transparent scope boundary (already accurately disclosed in `TARGET.md` L52–55 and `PROOF.md` L6–12):** Arbitrary fixed $k \ge 2$ ($\mathcal{P}^k(\mathcal{Z})$ vs. $\mathcal{Z}^k(\mathcal{Z})$ — note $L^*_\$ \in L(\mathcal{Z}^2(\mathcal{Z}))$ since $\mathcal{P}(\mathcal{Z}) \preceq_N \mathcal{P}(\mathcal{P}) \preceq_N \mathcal{Z}^2(\mathcal{Z})$ per L2909–2914), 2-way (`r = 2`), and Item 2 remain open and must remain explicitly excluded from any summary claim.

---

## 2. Adversarial Line-by-Line Audit of `PROOF.md`

- **§1–§2 (L16–52, $\mathcal{M}$ vs. $L^*_\$$):** Verified every transition against `paper.tex` L440–492 with full test-assignment maps $R \in \{\mathrm{true}, \mathrm{false}\}^T$. $\mathcal{M}$ is deterministic, $\varepsilon$-free, uses only valid $\mathcal{P}(\mathcal{Z})$ operations ($\mathsf{stay}_{\mathsf{inc}}, \mathsf{push}_{b,\mathsf{id}}, \mathsf{stay}_{\mathsf{id}}, \mathsf{stay}_{\mathsf{dec}}, \mathsf{pop}$), never pushes $\bot$, decrements only the top cell on $c^d$, and accepts precisely $L^*_\$$ (always at height $1$ with top $\bot$). Edge cases $u = \varepsilon$, $n = d = 0$ (`#$`), $d > n$, and $v \neq u^R$ all exact.
- **§3 Lemma 1 (L62–71, Suffix-Aligned Monotonicity):** All 7 operations of $F'$ checked; $\preceq$ is transitive and satisfies $\tau \preceq \alpha \tau$. Exact.
- **§3 Lemma 2 (L73–81, Prefix Replacement and Value Shift):** Equivalence of $\xi_\rho(i) = \alpha \eta_i$ ($\eta_i \in \mathbb{N}^+$) with $|\xi_\rho(i)| \ge |\alpha| + 1$ verified inductively; $\ell = 0$, $\alpha = \varepsilon$, $\alpha' = \varepsilon$, and $\mathsf{pop}$ (`|\gamma| = |\eta_i| >= 1`) all hold. Exact.
- **§3 Phase Indices & Lemma 3 (L83–108, One-Way Barrier):** Strict ordering $0 < T_1 < T_2 < T_3 < T_4$ for $n \ge 1$, $\varepsilon$-transitions at phase boundaries, finite tuple families $\theta, \psi$, well-definedness of $B(C, t) \in \mathbb{N}_{\ge 1}$, arithmetic $d_{\mathrm{rem}} \ge n - \lfloor n/2 \rfloor \ge B(C, t)$ for $n \ge 2 B(C, t)$, and boundary cases $\tau = T_1$, $\tau = T_2$, and $\tau' = T_3 + 1$ ($w_2 = \varepsilon$, $\lambda_{\tau'}$ preserved on the spliced run, $|\alpha| = j - 1 \ge 1$ ensuring $\mathsf{pop}$ at $\tau'$ is defined and lands at exact configuration $(q_\rho(\tau'), \xi_\rho(\tau'))$) all verified. Exact.
- **§3 Cell Lineage & Lemma 4 (L110–148, Positive Lineage-Cycle Pumping):** Backward lineage invariants $1 \le j_i \le |\xi(i)|$, monotonicity, $|v_{k+1} - v_k| \le 1$, no-positive-cycle induction $v_k \le |\{q(\tau_0), \dots, q(\tau_k)\}| - 1 \le s - 1$, edge cases $t_a = 0$, $t_c = t_0$, $|\pi| = 0$, $|\mu| = 0$ vs. $|\mu| \ge 1$, and Part (3) index check ($r = |\pi| - |\zeta'| \le |\pi| \le K_a \implies K_a - r + 1 \ge 1$, $r|\mu| \ge r$ entries in blocks $\ell \ge K_a - r + 1 > K_a - |\pi|$) all verified. Exact.
- **§4 Main Contradiction (L151–255):**
  - Counting induction (L155–162): $s = 1 \implies 22 < 256$; ratio $(s+1)(s+2)(4s+11)/(s^2(4s+7)) < 2 \cdot 3 \cdot 2 = 12 < 16$; also checked $s = 1$ through the entire argument (Claims 1–2 and Lemma 4 all hold at $s = 1$). Exact.
  - $K_u, t_0(u), t_{\mathrm{dip}}(u)$ (L164–177): discrete IVT gives $t_0(u) \in [0, T_1(u)]$, height $> K_u$ on $(t_0(u), t_{\mathrm{dip}}(u))$ guarantees $\xi(t_{\mathrm{dip}}(u)) = \pi_u(b_u)$ (including $t_0 = 0$ and $t_0 = t_{\mathrm{dip}} = T_1$). Exact.
  - **Claim 1 (L179–187, $|U_{\mathrm{small}}| \le s^3$):** Contrapositive of Lemma 3 forces $t_{\mathrm{dip}}(u) \in (T_2(u), T_3(u)]$; Lemma 2 swap produces $a^{n_{u_2} + n - n_{u_1}} u_1 \# c^{d_1(u_1) + n - d_1(u_2)} u_2^R \$ \notin L^*_\$$ (exponents $\ge 0$, $u_1 \neq u_2$). Exact.
  - **Claim 2 (L188–249, $|U_{\mathrm{big}}| \le s^2(t+2)(s+1)$):**
    - Lineage back from $T_3(u)$ to $t_{\mathrm{dip}}(u)$ cannot drop below $K_u$ (else an active push to $K_u$ would require height $K_u - 1$ inside $[t_{\mathrm{dip}}(u), T_3(u))$), so $j_{t_{\mathrm{dip}}(u)} = K_u$ and $|P_u| = M_u - 1$. Deleting $\le t + 1$ transitions reading $\{0, 1, \#\}$ leaves $\le t + 2$ contiguous $\{\varepsilon, c\}$-intervals; bounded $\implies M_u \le (t+2)(s+1)$.
    - **Subcase 2a (L198–232):** Checked edge case where $I$ precedes $T_2(u_1)$ (since transition $T_2(u_1)$ reading `#` is deleted, $I$ cannot straddle `#`; if $I$ precedes `#`, every transition in $I$ reads $\varepsilon$, so $m_c = 0$ and pumping inserts $\varepsilon^{K_c}$ cleanly leaving $u_1 \# c^n$ unchanged). Checked $i_b = T_3(u_1)$, $K_c = 0$, and extreme negative $\Delta_v$ (even when $\Delta_{K_c} + \Delta_v < 0$, Step 4 shifts by $\Delta_{K_c} \ge V_{u_2} \ge 0$ starting from $v_2 + \Delta_{K_c} \ge 0$). Height hypotheses of Lemma 2 hold on all three segments; $|\tau'_{u_1}| \ge H_{u_2}$ and all entries $\ge V_{u_2}$ give $\pi_{u_2}\tau_{u_2} \preceq \tau'_{u_1} \preceq \pi'_{u_2}\tau'_{u_1}$, so Lemma 1 completes the splice. Exact.
    - **Subcase 2b (L233–247):** Checked exhaustiveness (fibers of size $1$ already satisfy $|F_{p,r}| \le (t+2)(s+1)$), $|\pi_{u_2}| = 0$, $|\mu_{u_2}| = 0$, and $|\mu_{u_2}| \ge 1$ suffix alignment via Lemma 4(3). Exact.
  - Final contradiction (L250–255): $2^t \le s^3 + s^2(t+2)(s+1) < s^2(s+1)(t+3) < 2^t$. Exact.

### Minor Non-Blocking Editorial Notes
1. `PROOF.md` L10 writes `"for r = 1"` before introducing the notation $r \in \{1, 2\}$ from `paper.tex` Theorem `thm:equivStoragesNondeterministic` (clear from `"1-way"` on L8 and `"2-way"` on L12).
2. `PROOF.md` L145 writes `"\pi' = \alpha_0(\mu + 0)\cdots(\mu + K_a D)\zeta' (with \zeta' + K_a D)"` (unambiguous from L123).
3. `PROOF.md` L221 writes `"(q_*, \gamma_{\ell+1}(v_1 + \Delta_{\ell+1}))"` for $\ell = 0, \dots, K_c$, while $\Delta_\ell$ on L213 is defined on $\{0, \dots, K_c\}$; for $\ell = K_c$, the resulting top value is $v_2 + \Delta_{K_c} \ge 0$, as L221 immediately writes in the following sentence and uses in Step 4 (no shift $\Delta_{K_c+1}$ is ever invoked).

---

## 3. Verification Execution & Blind Adversarial Script

1. **Author `verify.py`:** `.venv/bin/python -B -W error -u targets/hk-1306.1069-pkz-vs-zkz/verify.py` → exit `0`, `ALL CHECKS PASSED`.
2. **External AST audit of `verify.py` (via independent script):** `floats=[]`, `divs=[]`, `bad_imports=[]`, `bad_calls=[]`.
3. **Independent blind zero-float adversarial script:**
   `/Users/kolin/.gemini/antigravity/brain/d34eb06a-aa28-4481-97dc-4f15e53bf7fc/scratch/audit_hk1306.py`
   Command: `.venv/bin/python -B -W error -u /Users/kolin/.gemini/antigravity/brain/d34eb06a-aa28-4481-97dc-4f15e53bf7fc/scratch/audit_hk1306.py` → exit `0`, `ALL BLIND AUDIT CHECKS PASSED`:
   - Strict `paper.tex` Def. 2 full $R$-map implementation of $\mathcal{M}$ vs. $L^*_\$$: `56,287` words (all length $\le 6$ plus structured boundaries; `21` accepted for length $\le 6$), deterministic, all accepting stacks height `1` with $\bot$.
   - Lemma 1: `243` dominated operation checks across all 7 ops of $F'$.
   - Lemma 4 adversarial cases: `t_a = 0`, `t_c = t_0`, `|pi| = 0`, `|mu| in {0, 1, 2}`, pop-before-climb, verified for `K_a in {0, 1, |pi|, |pi| + 3}`.
   - Subcase 2a adversarial stress tests: extreme negative `Delta_v = -10` (`v_1 = 10, v_2 = 0, V_{u_2} = 0, b_{u_2} = 0, D = 1` where `Delta_{K_c} + Delta_v = -10 < 0`), `K_c = 0`, and `i_b = T_3(u_1)`.
   - Expressive-power sanity check: explicit $\mathcal{Z}(\mathcal{Z})$ automaton accepts $\{u \# u^R \$\}$ on bounded stacks, confirming the necessity of coupling the $a^n \dots c^d$ counter barrier with $u \# \dots u^R$.
   - Counting inequalities verified for $s = 1..200$.
