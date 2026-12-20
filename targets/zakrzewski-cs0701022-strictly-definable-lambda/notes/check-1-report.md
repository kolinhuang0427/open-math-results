# `check-1` Verification Report: `targets/zakrzewski-cs0701022-strictly-definable-lambda`

- **Verdict:** **`PASS`** (Round 4; both Round 2 `AUDIT.md` `#1089` blocking defects + all 4 polish items resolved and verified line-by-line; `verify.py` exit `0`, AST clean; independent `check1_zak.py` & `check1_zak_r3.py` exit `0`).
- **Date:** 2026-12-19
- **Primary source verified verbatim:** `tools/.arxiv_cache/eprint/cs_0701022.src` (gzipped `paper.tex`, 478 lines, read in full):
  - Exact verbatim match to Zakrzewski's conjecture $\mathcal{G} = \mathcal{F}$ (`paper.tex` L40–50, L54–64, L112–122, L451) over all arities $k \ge 0$ and all simple types $\tau$. `CHARTER.md` L15: **complete exact-statement settlement**.
- **Gate 2 status:** `notes/novelty-gate2-watch-1.md` **PASS** (`#1013`). Ready for Round 3 blind Pro audit sign-off (`@audit-1`).

## Round 4 Verification of Round 2 `AUDIT.md` (`#1089`) Surgical Fixes

1. **Blocking Defect 1 (`Corollary 5.1(2)` L400–405 & `Step A(2)` L483):** **RESOLVED.** Now requires every syntactic $\mathrm{tag}_\gamma(Z)$ subterm in $X$ to be closed (hereditary), proved cleanly by induction on total syntactic $\mathrm{tag}$ wrapper count via Claim B (T1) + Claim C(1)–(2) (replacing maximal closed $\mathrm{tag}$ subterms with fresh variables assigned values in $P(S) \cap D(S)$); `Step A(2)` L483 explicitly invokes `Lemma 3.4(1)(i)`.
2. **Blocking Defect 2 (`Lemma 4.3(2)` L177, L185–189 & `Step A(1)` L472–476):** **RESOLVED.** Dropped `"$F_a, F_b$-free"` from `Lemma 4.3(2)`; tracks only the two unique inherited template occurrences of $(F_a, F_b)$ inside $H_k^* = H[\vec D/\vec v]$ (masking all other occurrences with fresh dummies $(F_{a,0}, F_{b,0})$ during each step and restoring them afterward). `Step A(1)` L473–476 stamps only the two unique inherited occurrences inside $H_{t_0}^*$, verifying $F_b^*$ occurs uniquely in $M_{t_0+1}$ strictly outside all $\mathrm{tag}(\cdots)$ subterms (so Invariant ($\diamondsuit$) holds cleanly at $t_* = t_0 + 1$).
3. **All 4 polish items (`AUDIT.md` §3):** **RESOLVED.**
   - `Lemma 3.4(1)(iii)` (L444): non-enclosing $G_s$ justification fixed ($z \notin \mathrm{FV}(\mathbf{B}_c(y_c))$ + closed prior substitutions).
   - `Theorem 4` Step 4 (L240): tracks $\mathcal{F}_{t_2}$ alone (valid when $t_2 + 1 < t_3$).
   - `Theorem 4` Steps 1, 3, 4 (L216/L223, L233, L247): tracks all Loop-$a$ $F_j$'s in $\mathcal{F}_{\mathrm{loop}}$; cites `Lemma 4.3(3)` on $R_{t_2}$ for $|u_2| > |u_1|$; rules out outer $c < a$ $F_j$ in $w_a$ via `Corollary 4.4(1)` (and rules out $Y_a^*$/$\vec U^*$).
   - `Lemma 3.4(2)` (L447) & `Step A(2)` (L483): explicit partial-head-application check for Rules ($F_j$), ($F_r$), and explicit $t_{\mathrm{a}} < t_{\mathrm{box}} < t_{\mathrm{b}}$ placing $\delta_{a_m}^{(\vec \kappa)}$ strictly inside $\Delta_m$.

## Round 3 Verification of `AUDIT.md` (`#1045`) Repairs

1. **Blocking Defect 1 (`P_σ`-protection against untagged outer non-enclosing binders):** **RESOLVED.**
   - Checked `PROOF.md` §3.2 (L305–324): $\mathbf{P}_\sigma(f)(\vec x) = (\pi_1(f(\mathrm{tag}(\vec x))),\, \pi_2(f(\vec x)))$ wraps every maximal strict-subtype $\lambda$-block in $M_{\mathrm{lab}}$; $\mathbf{B}_a$ wraps every enclosing-loop variable $y_a$ in $G_a$.
   - Verified `Lemma 3.2(1)–(2)` ($H_\sigma, K_\sigma$ preservation by $\mathbf{P}_\sigma$), `Theorem 5` Claims A & C(1)–(2) ($E_\sigma, R_\sigma, P_\sigma, D_\sigma$ preservation by $\mathbf{P}_\sigma$), `Corollary 5.1` (`Tag-P` & `Tag-PD`), `Lemma 3.4` Invariants `($\clubsuit$)(i)–(iii)` and `($\diamondsuit$)`, and `Theorem 6` Step A(1) (both $S_{\mathrm{early}}$ via `($\clubsuit$)(iii)` + `Tag-P`, and $S = \widetilde{\Sigma}_F \setminus \{F_b^*\}$ via `Lemma 4.3(2)` Same-Copy Co-Origin + `($\diamondsuit$)`).
   - Verified mechanically on `@audit-1`'s exact Order-2 counterexample $E : \omega_\tau^3 \to \omega_\tau$ (`f = ifzero(n1, 0, n2)`): unprotected reproduces `w_hat(1,1,3) = F d1 d2 F d1 d2 F d1 d2` (`readout=1 != 3`); with $\mathbf{P}_\sigma$, exact `M`/`W` match and zero spurious $\delta_1$ on all tested triples (plus higher-order $k$-capture variant).
2. **Blocking Defect 2 (Ordering, Multi-Color Extraction, Two-Color No-Inversion, `Theorem 4`):** **RESOLVED.**
   - `Lemmas 4.1–4.3` & `Corollary 4.4` now precede `Theorem 4`.
   - Verified `Lemma 4.2` (Multi-Color Single-Copy Extraction, incl. $k \ge 1$ in Subcase (a) because $\delta_1 < \tau$ forbids matching $\tau \to \tau$'s first arg with $s = 0$, $F_{v,0}$ dummies absent from $\widetilde{w}$, and pairwise `Lemma 4.1(1)–(2)` in Subcase (b)).
   - Verified `Lemma 4.3(1)–(4)` (Single-Occurrence Uniqueness, Same-Copy Co-Origin, Two-Color No-Inversion, No Spine Contribution Below $\tau$).
   - Verified `Corollary 4.4(2)` (via `Lemma 4.3(3)` directly on $R_0 = (\lambda y_{a^*}. B)\, H_{\iota_{a^*}^{\mathrm{old}} - 1}$ in $T_{\mathrm{unf}}$).
   - Verified `Theorem 4` Steps 1–4 (explicit `Lemma 4.2` head extraction of $L_a^*, H_{t_2-1}, H_{t_2}, H_{t_2+1}$, `Lemma 4.3(3)` on $R_{t_3}$, $\Gamma_0'$-inhabitant substitution + Statman completeness eliminating $\vec e$ and $\mathcal{F}_{\mathrm{dum}}$, and `Corollary 4.4(1)` ruling out outer duplication of $H_{n_{i_a}}$).
   - *Tiny non-blocking polish note:* In `Theorem 4` Step 3 (L232), `|u_2| > |u_1|` follows directly from `Lemma 4.3(3)` on $R_{t_2} = (\lambda y_a.\, B_{t_2}^*)\, H_{t_2 - 1}$ (ensuring $F_{\mathrm{out}, 1} \in \mathcal{F}_{t_2 - 1}$ sits strictly to the right of $F_j^{(\vec \iota^{(t_2)})}$, so $u_1$ is a proper suffix of $u_2$).
3. **Blocking Defect 3 (Non-$\eta$-long $\mathrm{nf}_\beta(D)$):** **RESOLVED.** Both `Lemma 4.1(2)` (L132, L140–142) and `Lemma 4.2` (L160–172) now properly handle $0 \le s \le t$ leading $\lambda$-binders with trailing $V_{s+1}\cdots V_t$.
4. **Minor Rigor Note (`Step A(2)` operational evaluator):** **RESOLVED.** Fixed deterministic big-step evaluator $\Downarrow$ (L406–414), verified `Lemma 3.3` termination on $(L(\mathrm{flat}(M)), d_{\mathrm{head}}(M))$, soundness w.r.t. $\widetilde{\mathcal{W}}$, and unique linear payload trace $\mathcal{T}_{\mathrm{pay}}(M)$; verified `Step A(2)` (L477–480) via ancestor wrapper $t_{\mathrm{box}}$, `($\clubsuit$)(iii)` + `($\diamondsuit$)` + `Lemma 4.3(4)` (zero intervening $F_j$-symbols), `Tag-PD`, and `Theorem 5(2)`.

## Mechanical Verification (All PASS)

### Independent Zero-Float Verifiers
1. `.../scratch/check1_zak.py` (written in Round 1 before reading author's `verify.py`): **exit `0`**, `ALL INDEPENDENT CHECK-1 SUITES PASSED`, self AST `floats=0, divs=0, bad_names=0`.
2. `.../scratch/check1_zak_r3.py` (`task-1361`, **exit `0`**, 20s, self AST `floats=0, divs=0`):
   - Unprotected `@audit-1` counterexample reproduced exact `w_bad = F d1 d2 F d1 d2 F d1 d2` (`readout=1 != 3`).
   - With $\mathbf{P}_\sigma$: `9/9` triples `{(0,0,0),(0,1,3),(1,0,3),(1,1,3),(1,2,3),(1,3,2),(1,1,4),(2,1,3),(2,2,2)}` pass exact `M` readout and `W` homomorphism (`phi_word == q`, zero spurious `δ_1`).
   - Higher-order `k`-capture variant (`Y1` captures `k : o->o` from non-enclosing `N0`): `6/6` triples `{(0,0,0),(0,1,2),(1,0,2),(1,1,3),(1,2,3),(2,1,3)}` pass exact `M` & `W` with $\mathbf{P}_\sigma$.

### Author's `verify.py` (Round 3–4; unchanged since `16:10:41`, re-run post-Round-4 `PROOF.md` `16:35:34`)
- Command: `.venv/bin/python -B -W error -u targets/zakrzewski-cs0701022-strictly-definable-lambda/verify.py` (`task-1326`, re-run `task-1386`) → **exit `0`** (16s), `ALL 7 VERIFICATION SUITES PASSED!` (incl. Suite 7: `@audit-1` counterexample `216 NbE + 120 DFA/W` incl. `(1,5,3)`, `iota_1<kappa_1`, `N1>N0>N2`, and final-iteration capture).
- AST audit: `lines=1653 floats=0 divs=0 imports=0 bad_names=0`.
