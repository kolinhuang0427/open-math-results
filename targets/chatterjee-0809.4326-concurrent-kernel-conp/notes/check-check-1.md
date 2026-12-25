# Gate 1 Independent Verification — `chatterjee-0809.4326-concurrent-kernel-conp`

- **Verifier:** `check-1`
- **Verdict:** **PASS** (1 tiny typo fix requested in `PROOF.md:158–160` + 1 minor clarity note)
- **Target:** [TARGET.md](file:///Users/kolin/Documents/open-math/targets/chatterjee-0809.4326-concurrent-kernel-conp/TARGET.md) (36 lines)
- **Proof:** [PROOF.md](file:///Users/kolin/Documents/open-math/targets/chatterjee-0809.4326-concurrent-kernel-conp/PROOF.md) (192 lines)
- **Finder verifier:** [verify.py](file:///Users/kolin/Documents/open-math/targets/chatterjee-0809.4326-concurrent-kernel-conp/verify.py) (506 lines)

## 1. File & Dedup Checks

- `TARGET.md`, `PROOF.md`, and `verify.py` all exist; `CONTESTED.md` is absent.
- `grep -En '0809\.4326|chatterjee-0809|concurrent-kernel' INDEX.md RESULTS.md` -> no hits (`NO_INDEX_RESULTS_HITS`).
- `ls -d targets/*0809.4326* targets/*chatterjee*` -> only `targets/chatterjee-0809.4326-concurrent-kernel-conp` (other `chatterjee-*` slugs are unrelated papers).

## 2. Primary Source Verification

- Fetched `https://arxiv.org/e-print/0809.4326` (`HTTP 200`) to `scratch/src_0809.4326/` and read `discussion.tex`, `definitions.tex`, `metrics.tex`, `average.tex`, and `concurrent.tex:340–368`:
  - `discussion.tex:72–76` matches the quoted open problem in `TARGET.md` and `PROOF.md` verbatim.
  - `concurrent.tex:362–368` confirms the paper's `O(|G|^{O(|G|^3)})` real-closed-fields algorithm for both $s \preceq_1 t$ and $s \simeq_g t$.
  - `definitions.tex` confirms game structures $\langle S, [\cdot], \mathrm{Moves}, \Gamma_1, \Gamma_2, \delta \rangle$, valuation interval $[\theta_1, \theta_2]$, finite set $\mathcal{V}$ of observation variables, propositional distance $p(s,t)$, and $\mathrm{Pre}_1$.
  - `metrics.tex` confirms $C(d)$, $H_{\preceq_1}$, $H_{\simeq_1}$, $H_{\preceq_1}^\alpha$, least/least-symmetrical fixpoints, and kernels $[s \preceq_1 t] = 0$, $[s \simeq_g t] = 0$.
  - `average.tex:275–281,434–473` confirms $H_{\tpriosim_1}^\alpha(d)(s,t) = p(s,t) + \alpha \sup_{k \in C(d)}(\mathrm{Pre}_1(k)(s)-\mathrm{Pre}_1(k)(t))$ and Theorem `thm-metric-kernel-canonicity`.

## 3. Mathematical Audit

- **Lemma 1 (Well-definedness & poly size):** Verified exact zero-sum vectors $\alpha_{a,c}$, $\ell_1$ bounds ($2+2\eta \le 2.01$, $<2$, $2$, $73/10 < 8$), nonnegativity and exact integrality over $D = 800(n+1)(n+2)$ (`p(u) = 800(n+1)/D`, `S_sc = 1/(8(n+2))`, constants scaled by `100(n+1)` give `1, 10, 100, 65(n+1), 100(n+1)`). Every transition probability is strictly in $(0,1)$ and polynomial in unary ($O(n^4(n+m))$). Repeated literals within a clause are handled correctly by literal sum.
- **Lemma 2 (Exact fixpoint at $d^2$):** Verified $V_{s'}(k) = \max(V_t(k), p\cdot k)$, $d^0=0$, $d^1=p$, $d^2(t,s')=0$, $d^2(s',t)=\gamma$, $d^2=\theta_2-\theta_1$ elsewhere; triangle inequality holds on $d^1, d^2, d^2_{\mathrm{bis}}$; extending any $k|_U \in [\theta_1,\theta_2]^U$ by $k(s')=k(t)=\theta_1$ stays inside $C(d^2)$ and $C(d^2_{\mathrm{bis}})$, so $d^2 = [\preceq_1]$ and $d^2_{\mathrm{bis}} = [\simeq_g]$ are exact least (symmetrical) fixpoints. Same argument gives $\alpha\gamma$ for $H_{\preceq_1}^\alpha, H_{\simeq_1}^\alpha$ ($\alpha \in (0,1)$) and directly for $H_{\tpriosim_1}^\alpha$ (`average.tex:275`).
- **Lemma 3 Direction 1 ($\varphi$ SAT $\implies V_t(k) < p\cdot k$):** Explicit $(k, w)$ achieves row-wise upper bounds $-\eta$, $-\eta$, $-1/(n(n+1))$, $-\delta$, and $-7/20$ (times $\tilde{k}_0 = \theta_2 - \theta_1 > 0$) without invoking minimax. All strictly negative for every $n \ge 1$.
  - **Nit 1 (tiny typo, `PROOF.md:158–160`):** `PROOF.md:158` writes `$\varepsilon := \min(\eta, \frac{1}{n(n+1)}, \delta, \frac{7}{20}) = \eta > 0$` and uses `\eta` on lines 158–160. That equality fails for all $n \ge 101$ because $\frac{1}{n(n+1)} < \frac{1}{100(n+1)} = \eta$ (e.g., at $n=101$, the $b_i$ row gives $-1/10302 > -1/10200 = -\eta$). Drop `= \eta` and replace the 3 subsequent `\eta` occurrences on lines 158–160 with `\varepsilon`. The proof and theorem remain completely valid since $\varepsilon > 0$ for all $n \ge 1$.
- **Lemma 3 Direction 2 ($\varphi$ UNSAT $\implies V_t(k) \ge p\cdot k$):** Every case is exhaustive and exact without invoking minimax: Cases 1–2 handle $\tilde{k}_i \le -\eta\tilde{k}_0$ or $\ge (1+\eta)\tilde{k}_0$ (also ruling out $\tilde{k}_0 \le 0$ since $n \ge 1$); Case 3 guarantees $\tilde{k}_0 > 0$ and $L(\ell) > -\eta\tilde{k}_0$; Subcase 3a (`5/6` `a_bool` + `1/6` `b_j`) achieves $6\sum y_1(\alpha\cdot k) \ge \frac{1}{2(n+1)}\tilde{k}_0 > 0$ for $c\in\{j,\bar{j}\}$ and $> \frac{45}{100(n+1)}\tilde{k}_0 > 0$ for $c\in\{i,\bar{i}\}$, $i\ne j$; Subcase 3b rounds cleanly to a Boolean assignment $x$ and plays a falsified clause $a_{C_r}$, giving $> (\frac{13}{20} - \frac{3}{5})\tilde{k}_0 = \frac{1}{20}\tilde{k}_0 > 0$ (including repeated literals).
- **Nit 2 (minor clarity note, `PROOF.md:12,132`):** `thm-metric-kernel-canonicity` (`average.tex:434–443`) states equivalence for simulation; for discounted total-reward bisimulation $[\tpriobis_g]^\alpha$, the direct $d^2$ Picard calculation on $H_{\tpriosim_1}^\alpha$ (`average.tex:275–281`) already gives $[s' \tpriosim_1 t]^\alpha = [s' \tpriobis_g t]^\alpha = \alpha\gamma$ self-containedly (avoiding reliance on the terse proof of `thm-metric-kernel-canonicity`).
- **Nit 3 (minor `verify.py` comment nits):** `verify.py:425–437` sets `u_sink = k0_base, u_0 = 6*k0_base` ($\tilde{k}_0 = 5k_0$), so `vals_i` checks `±5` near `0` and $\tilde{k}_0$ rather than exact $-\eta\tilde{k}_0$ / $(1+\eta)\tilde{k}_0$; `verify.py:478` comment mentions `unsat_n1, d^2(s',t)=0` while lines 486–490 only assert `d_sat == -1` on `sat_n1_pos`. Harmless.

## 4. Independent Clean-Room & Finder Verifier Runs

- **Clean-room script:** [check_chatterjee08.py](file:///Users/kolin/.gemini/antigravity/brain/51f34363-cd3f-4446-a07c-9ecf74f01c33/scratch/check_chatterjee08.py) (exact `Fraction` arithmetic, zero floats, written and run before reading `verify.py`), run with `.venv/bin/python -B -W error -u` (exit `0`):
  - `LINE158_CHECK: confirmed for n=101: b1_val=-1/10302 > -eta=-1/10200 (eps=1/(n(n+1))=1/10302)`
  - `CLEAN-ROOM PASSED: sat_checks=3 unsat_checks=206`
  - Covers exact Lemma 1 distribution/integrality/L1 checks, Lemma 2 abstract `d^2`/`d^2_bis` triangle-inequality & `C(d)` extension checks for $\alpha \in \{1, 1/2, 9/10\}$ and arbitrary $[\theta_1,\theta_2]$, SAT witnesses on both $[0,1]$ and $[-3,7]$, and UNSAT boundary points (`-eta`, `1/5`, `1/2`, `4/5`, `1+eta`, corners, non-unit interval) plus repeated literals.
- **Finder `verify.py` AST audit:** `lines=506`, `imports=['ast', 'builtins', 'os', 'sys']`, `floats=0`, `divs=0`, `fdivs=1` (`tmp //= 5` base-5 digit extraction at line 456).
- **Finder `verify.py` run:** `.venv/bin/python -B -W error -u targets/chatterjee-0809.4326-concurrent-kernel-conp/verify.py` (exit `0`):
  - `AST_CLEAN`
  - `PASS: sat=6 unsat=6 total_instances=12 unsat_k_checks=595`

## 5. Gate 2 Residuals (for `watch-3`)

- Confirm *LMCS* `6(3:13):1–27` (2010, `doi:10.2168/lmcs-6(3:13)2010`) VoR Open Problems matches `arXiv:0809.4326` `discussion.tex:72–76`.
- Check citers (esp. Chatterjee, de Alfaro, Majumdar, Raman, van Breugel, Worrell, Bacci, Mardare, Larsen, Fearnley, Hansen, Ibsen-Jensen, Miltersen, Kiefer, Tang, Chen, Fu, Haddad, Ferns, Panangaden, Precup) for any published `coNP`-/`NP`-/`∃R`-/`PSPACE`-hardness or polynomial-time algorithm for concurrent game simulation/bisimulation metric kernels.
