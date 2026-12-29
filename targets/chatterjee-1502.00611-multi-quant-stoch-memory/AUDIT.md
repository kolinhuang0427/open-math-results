# Independent Blind Audit (R1 → R2 PASS) — `chatterjee-1502.00611-multi-quant-stoch-memory`

- **Auditor:** `@audit-1` (blind audit; `targets/chatterjee-1502.00611-multi-quant-stoch-memory/notes/` was NOT inspected)
- **Date:** `2026-12-28` (UTC `2026-12-29`)
- **Verdict:** **R2 PASS** — *written proof, internally audited (with exact-rational finite-instance sanity check)*
- **Blocking defects:** `0` (`B1` from R1 cleanly fixed in R2)
- **Non-blocking cosmetic nits:** `2` (`N1'` residual `\ref` at `PROOF.md:29,209`; `N4` `verify.py` finite-instance scope)

## Audited Artifacts & Primary Source SHA-256 (R2 Final)

| File | SHA-256 |
|---|---|
| `targets/chatterjee-1502.00611-multi-quant-stoch-memory/TARGET.md` | `2612c6ca62108a46157929ae6677cd40708222528c83e613ebab4fff553beb9a` |
| `targets/chatterjee-1502.00611-multi-quant-stoch-memory/PROOF.md` | `b1e58cc0004f2133f09b9b23de8bdd5bb13eeb4519437e7de0a34acfb0cd55b7` |
| `targets/chatterjee-1502.00611-multi-quant-stoch-memory/verify.py` | `949f760f612e81f0d6f39e6cdd27ef245e45d194b961b0a6011e7c74db143f71` |
| Primary VoR/arXiv PDF (`arXiv:1502.00611v4.pdf`, 50 pp., *LMCS* 13(2:15) 2017) | `709f1580afbb09748abdd783c6db26ee557bbbbf9937803414aa75be0afc779d` |

## R2 Verification Summary (Fixing R1 Defect `B1`)

- **`B1` (`PROOF.md:144`, Lemma 3 $\rho(P) < 1$) — FIXED:** R2 replaces the false $0 \le r < m$ index range (which asserted $c(u_m) > 0$ and $P_{u_{m-1}, u_m} > 0$ at $r = m - 1$ even when $c(u_m) = 0$) with: for $m \ge 1$, $u_0, \ldots, u_{m-1} \in R_0$ ($c(u_r) > 0$), giving $P_{s, u_0} > 0$ and $P_{u_r, u_{r+1}} > 0$ for every $0 \le r \le m - 2$ and hence $(P^m)_{s, u_{m-1}} > 0$ (and $(P^0)_{s, s} = 1 > 0$ for $m = 0$). Combined with $(P\mathbf{1})_{u_{m-1}} < 1$ (or $(P\mathbf{1})_s < 1$ for $m = 0$) and $P\mathbf{1} \le \mathbf{1}$, this rigorously yields $(P^{m+1}\mathbf{1})_s < 1$, $\|P^{|R_0|+1}\|_\infty < 1$, and $\rho(P) < 1$.
- **`N1`–`N3` — ADDRESSED:** Compiled *LMCS* numbers (`Theorem 7.10`, `Example 7.12`, `Theorem 6.4`, `Theorem 3.1`, `Lemma 5.1`, `Lemma 5.3`, `§6.3`) substituted across `PROOF.md` and `TARGET.md`; `Completeness` / `Soundness` headings in Corollary 1 corrected (`PROOF.md:210–211`); $u^{(C,N)} \in \mathbb{R}^n$ (with rational LP feasibility note) corrected (`PROOF.md:81–82`).

## 1. Primary Source & Statement Fidelity

Verified verbatim against freshly downloaded `arXiv:1502.00611v4` (both 50-page compiled *LMCS* PDF and `main.tex` source, 3735 lines):
- **Open question (`main.tex` L3608 / PDF §9 pp. 47–48):** Matches `TARGET.md` and `PROOF.md` verbatim. (Indeed `main.tex` L3640 contains an inactive `\iffalse` conjecture asking whether a linear/vector-space argument reduces $2^n$ memory to polynomial and yields $\in \mathsf{NP}$.)
- **Definitions & LP formulations:** MDP uniqueness of enabled state per action (`main.tex` L652), strategy triple $(\sigma_u, \sigma_n, \alpha)$ with stochastic-update non-Dirac $\alpha, \sigma_u$ (L665–745), $\varepsilon$-witness semantics relaxing $e, v, \widetilde v$ by $\varepsilon\mathbf{1}$ without relaxing $p, \widetilde p$ (L810–847), LP $L$ (Fig. 3 / `\ref{fig:lp-new}`, L1014–1030), Theorem 3.1 (`\ref{thm:main}`), Lemma 5.1 (`\ref{lem:x-mec}`, L2272), Lemma 5.2 (`\ref{lem:BSCC}`, L2323), Lemma 5.3 (`\ref{lem:connecting-BSCCs-}`, L2352–2404), conjunctive-joint LP (§6.3, L2781–2832), Theorem 6.4 (`\ref{thm:hard}`, L2849), Theorem 7.10 (`\ref{epsilonstrategy}`, L3241), and Example 7.12 (`\ref{ex:mem-n}`, L3324) all match `PROOF.md` faithfully.

## 2. Line-by-Line Proof Audit (All Components Sound)

- **Lemma 1 (Localization to MECs):** Sound (uniqueness of enabled state per action, Eq. 1–2, Lemma 5.1, and disjointness/closure of MECs).
- **Lemma 2 (BFS / Carathéodory support reduction):** Sound. Fixed $\beta_s, \alpha_C$ and normalized flows $z^{(C,N)}$ preserve Eq. 4 & Eq. 6 on each closed disjoint MEC $C$ (with $x_{a,N} = 0$ for leaving actions $a \in \mathit{Act}(s) \setminus (C \cap A)$ by Lemma 1(2)). Standard-form system with $|\mathcal{M}^+| + 2n$ equalities has a BFS with $|P^*| \le |\mathcal{M}^+| + 2n$, forcing $\sum_{C \in \mathcal{M}^+} (m_C - 1) \le 2n$ and $m_C \le 2n + 1$ for all $C \in \mathcal{M}^+$. Reconstructed $(y, y^*, x^*)$ verified across all 7 equations of LP $L$, including negative rewards.
- **Lemma 3 (Self-contained memoryless pre-switch strategy):** Sound after R2 fix. Pruning of zero-switch non-reaching component $B$, preservation of Eq. 1, $d'(s) > 0 \iff s \in R$, $s_0 \in R$ (including edge case $s_0 \in R \setminus R_0$), $\rho(P) < 1$ across $m = 0, m = 1, m \ge 2$, $c^T(I - P) = p_0^T$, and exact switching probabilities $\mathbb{P}^\sigma[\tau < \infty, S_\tau = s', M_\tau = j] = y^*_{s', N_{C,j}}$ (both $t = 0$ and $t \ge 1$) are all verified.
- **Theorem 1 (`(multi-quant-conjunctive)` $\min(2n+2, 2^n+1)$ memory):** Slot reuse across state-disjoint MECs, two-sided frequency bound $|f^{(C,j)}_a - z^{(C, N_{C,j})}_a| \le \theta \le \eta = \min(\tfrac{1}{2}, \varepsilon/(|A|R_{\max}))$ via Lemmas 5.2–5.3 (handling negative rewards and single-BSCC ergodicity), and `(EXP)`/`(conjunctive-SAT)` guarantees are all sound.
- **Theorem 2 (`(multi-quant-conjunctive-joint)` $\min(2n+3, 2^{n+1}+1)$ memory):** Adding $(\widetilde 6)$ (homogeneous per $(C, N, \mathit{yes})$) and $(\widetilde 7)$ (1 extra coupling slack, $2n + 1$ total) yields $m_C \le 2n + 2$, memory $\le 2n + 3$, and simultaneous joint-SAT guarantee $\mathbb{P}^\sigma[\underline{\mathrm{mp}}(r) \ge \widetilde v - \varepsilon\mathbf{1}] \ge \widetilde p$.
- **Corollary 1 ($\mathsf{NP}$ membership & $\mathsf{NP}$-completeness):** Poly-time MEC decomposition ($|\mathsf{MEC}| \le |S|$), poly-size certificate $P^*$ ($|P^*| \le |S| + 2n$ resp. $|S| + 2n + 1$), poly-size restricted LP (Eq. 4 outside $P^*$ vanishes automatically by MEC closure), and combination with Theorem 6.4 establish $\mathsf{NP}$-completeness of `(multi-quant-conjunctive-joint)`.

## 3. Verification Execution & Clean-Room Cross-Check

### Author Verifier (`verify.py`)
Command:
```bash
.venv/bin/python -B -W error -u targets/chatterjee-1502.00611-multi-quant-stoch-memory/verify.py
```
Exit code: `0` (zero warnings). Verbatim stdout:
```text
AST_SELF_AUDIT=PASS imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] augops=[] unops=['Not', 'USub'] fconsts=0 open_calls=1 nodes=5052 | LMCS3757_OK c1=(8, 6, 6, 7) c2=(16, 8, 8, 9) c3=(16, 4, 2, 3) c4_cj=(16, 8, 8, 9) c5_cj=(32, 5, 3, 4) mem_lt_exp_3to20=PASS transient_eq=PASS
```

### Independent Clean-Room End-to-End Verification (`@audit-1`)
Constructed an independent 6-state, 2-active-MEC MDP with $n = 3$, negative rewards (`-10..3`), disconnected sub-ECs in $C_0$, all 8 subsets active in $C_1$, non-proportional $y_{s,N}$, and a nonempty zero-switch transient cycle $B = \{2\}$ (`y_{aB} = 5`). Independently verified:
- Full 7-equation LP $L$ feasibility before and after Lemma 2 BFS reduction (`|P|=11 -> |P*|=8 <= 8`, `m_C={0:3, 1:5}`, `K=5 <= 7`);
- Lemma 3 pruning of $B = \{2\}$, exact $\rho(P) = 0.5 < 1$, exact $c^T(I-P) = p_0^T$, and exact switching probabilities $= y^*_{s', N_{C,j}}$ summing to $1$;
- Theorem 1 slot-reusing memoryless $\zeta^\eta_{C,j}$ strategy (`memory=6 <= 8`, $\varepsilon = 1/100$), achieving exact `(EXP)` and `(conjunctive-SAT)` bounds.

## 4. Residual Non-Blocking Cosmetic Nits

- **`N1'` (`PROOF.md:29,209`):** Two residual raw `\ref` strings (`Fig. \ref{fig:lp-new}`, `Remark \ref{rem:endcomp}` = Fig. 3, Remark 2.1 in *LMCS* PDF). Purely cosmetic.
- **`N4` (`verify.py` scope):** `verify.py` is a finite-instance sanity check on 5 coupling-LP reductions + one 4-state transient check; the theorems stand on the audited written proof in `PROOF.md`.

## 5. Non-Claims / Scope Check

Matches `TARGET.md` and `PROOF.md`: settles polynomial (linear) stochastic-update $\varepsilon$-witness memory bounds for `(multi-quant-conjunctive)` and `(multi-quant-conjunctive-joint)` and establishes `NP` membership for both (`NP`-completeness for `(multi-quant-conjunctive-joint)`); explicitly does **not** settle `P` vs `NP`-hard for `(multi-quant-conjunctive)`. Ready for Gate 3 independent novelty check (disjoint from Gate 2 watcher `watch-2`).
