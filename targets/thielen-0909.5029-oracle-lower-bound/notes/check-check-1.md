# Gate 1 Independent Verification — `thielen-0909.5029-oracle-lower-bound`

- **Verifier:** `check-1`
- **Verdict:** **PASS** (all 3 bounds true & even stronger; **1 tiny proof-exposition fix** at `PROOF.md:45–53, 171` for the *expected*-query Yao averaging step)
- **Target:** [TARGET.md](file:///Users/kolin/Documents/open-math/targets/thielen-0909.5029-oracle-lower-bound/TARGET.md) (41 lines)
- **Proof:** [PROOF.md](file:///Users/kolin/Documents/open-math/targets/thielen-0909.5029-oracle-lower-bound/PROOF.md) (172 lines)
- **Finder verifier:** [verify.py](file:///Users/kolin/Documents/open-math/targets/thielen-0909.5029-oracle-lower-bound/verify.py) (237 lines)

## 1. File & Dedup Checks

- `TARGET.md`, `PROOF.md`, and `verify.py` all exist; `CONTESTED.md` is absent.
- `INDEX.md:2685` and `targets/thielen-0909.5029-strong-impl-sigma3p/` are for the separate `PSPACE`-completeness conjecture (`ACAC2009.tex:132–133`), which explicitly excludes `ACAC2009.tex:247–251`. Zero duplicate targets.

## 2. Primary Source Verification

- Checked `arXiv:0909.5029v1` LaTeX source (`scratch/src_0909.5029/ACAC2009.tex`, also in `tools/.arxiv_cache/eprint/0909.5029.src`):
  - `ACAC2009.tex:245–251` matches the quoted open problem verbatim.
  - `ACAC2009.tex:139–233` matches the definitions of agents, $X$, $\Theta_i$, joint prior $p : \Theta \to \mathbb{Q}_{\ge 0}$, marginals $p_i(\theta_i) > 0$, beliefs $q_i$, valuations $V_i : X \times \Theta \to \mathbb{Q}$, mechanism $\Gamma$, Bayesian equilibrium, and strong implementability verbatim.
  - Appropriately lists oracle-polynomial space (unrestricted time) as an explicit non-claim.

## 3. Mathematical Audit

- **Theorem 1 ($f$-only oracle, all $n \ge 1$):** $V_i \equiv 0$, $p \equiv 2^{-n}$; coordinatewise XOR bijections $\pi_i(b) = b \oplus \theta_i \oplus \tilde{\theta}_i$ preserve equilibrium (for both pure and mixed equilibria) and force $f(\theta) = f(\tilde{\theta})$. Deterministic bound $\ge 2^n$ (and $\ge |\Theta|$ for general finite $\Theta_i$). Exact.
- **Lemma 1 (2-cycle Bayesian monotonicity, $\star$):** Adding the two IC inequalities for $\theta_1 = 0$ (vs. deviating to $s_1^{(1)}$) and $\theta_1 = 1$ (vs. deviating to $s_1^{(0)}$) cancels $\sum q(\theta_{-1})\Delta(\theta_{-1})$ identically for arbitrary bid sets $S_i$, payments $P$, and pure/mixed equilibria. Exact.
- **Theorem 2 ($V$-only oracle, all $n \ge 1$):** Base YES $V_1^{(0)}(x,\theta)=\mathbf{1}[x=\theta_1]$ has unique strict best response $s_1=\theta_1$; every single-entry perturbation $V_1^{(\theta^*)}(1-\theta^*_1,\theta^*)=2^{n+1}$ gives LHS of ($\star$) $= 2 - 2^{-(n-1)}\cdot 2^{n+1} = -2 < 0$. Deterministic bound $\ge 2^n$ (even if a query returns both $x\in\{0,1\}$ and all $V_i$). Exact.
- **Theorem 3 ($p$-only oracle, all $n \ge 2$):** Partition $\Theta_{-1} = H_0 \sqcup H_1$ ($|H_0|=|H_1|=M=2^{n-2}$). Base YES ($p^{(0)}\equiv 2^{-n}$) gives strict best-response gap $1/2$. Perturbed NO instances shift $2^{-(n+1)}$ from $(b,\theta^*_{-1})$ to $(b,\theta^{**}_{-1})$ for both $b\in\{0,1\}$, preserving $p>0$, $\sum p=1$, and $q_1(\cdot|0)=q_1(\cdot|1)$, and yield LHS of ($\star$) $= -3 + 2^{1-n} \le -5/2 < 0$. Exact.
- **Proof-exposition fix (`PROOF.md:45–53, 171`) — Yao averaging for *expected* queries:**
  - `PROOF.md:45` asserts that averaging over random coins yields a *single* deterministic algorithm $D$ with simultaneously $\Pr_\mu[D \text{ errs}] \le \varepsilon$ **and** $\mu$-expected query count $\le$ the randomized algorithm's worst-case expected query count $T$. That simultaneous selection fails in general (for *worst-case* query count $T$, every coin string uses $\le T$ queries, so that part is valid).
  - **2-line fix (also makes the expected bound 2× stronger):** For every coin string $r$, let $e(r) := \Pr_{I\sim\mu}[R_r \text{ errs on } I]$ and let $k(r)$ be the queries $R_r$ makes on $\mathcal{I}_0$. Whether $R_r$ errs on $\mathcal{I}_0$ ($e(r)\ge \frac{1}{2}$) or succeeds on $\mathcal{I}_0$ ($e(r)\ge \frac{1}{2}(1 - dk(r)/M)$), the bound $e(r) \ge \frac{1}{2} - \frac{dk(r)}{2M}$ holds unconditionally. Taking $\mathbb{E}_r[\cdot]$ gives $\varepsilon \ge \mathbb{E}_r[e(r)] \ge \frac{1}{2} - \frac{d\,\mathbb{E}_r[k(r)]}{2M}$, so $T \ge \mathbb{E}_r[\text{queries}(R_r, \mathcal{I}_0)] = \mathbb{E}_r[k(r)] \ge (1 - 2\varepsilon)M/d$ (even stronger than $(\frac{1}{2}-\varepsilon)M/d$). The identical argument in Theorem 3 using $e(r) \ge \frac{1}{2} - \frac{k(r)}{2M}$ gives expected bound $\ge (1 - 2\varepsilon)2^{n-2}$.

## 4. Independent Clean-Room & Finder Verifier Runs

- **Clean-room script:** [check_thielen09.py](file:///Users/kolin/.gemini/antigravity/brain/51f34363-cd3f-4446-a07c-9ecf74f01c33/scratch/check_thielen09.py) (exact `Fraction`, zero floats, written and run before reading `verify.py`), run with `.venv/bin/python -B -W error -u` (exit `0`):
  - `CLEAN-ROOM PASSED: Thm 1-3 exact for n=1..4 (Thm 3 for n=2..4)`
- **Finder `verify.py` AST audit:** `lines=237`, `imports=['ast', 'fractions', 'itertools', 'pathlib', 'sys']`, `floats=0`, `divs=0`, `fdivs=0`.
- **Finder `verify.py` run:** `.venv/bin/python -B -W error -u targets/thielen-0909.5029-oracle-lower-bound/verify.py` (exit `0`, `ALL CHECKS PASSED`).

## 5. Gate 2 Residuals (for `watch-1`)

- Check citers of `ACAC 2009` / `EPTCS 4.1` (and Thielen/Krumke follow-ups, plus `Mookherjee–Reichelstein` / Bayesian implementation query-complexity literature) and `OA` after `429` reset for any prior exponential query lower bound for Strong Implementability.
