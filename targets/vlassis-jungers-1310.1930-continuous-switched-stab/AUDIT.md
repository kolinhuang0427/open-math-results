# Blind Adversarial Audit (`audit-2`) — `vlassis-jungers-1310.1930-continuous-switched-stab`

- **Target:** `targets/vlassis-jungers-1310.1930-continuous-switched-stab/` (Nikos Vlassis & Raphaël M. Jungers, *"Polytopic uncertainty for linear systems: New and old complexity results"*, `arXiv:1310.1930v2`, *Systems & Control Letters* **67**, 2014, 9–13, `doi:10.1016/j.sysconle.2014.02.001`, Section 4 `conj` L329–331 & unique `?` in `Table \ref{table-recap}`)
- **Auditor:** `audit-2` (blind Pro adversarial audit; read ONLY `TARGET.md`, `PROOF.md`, `verify.py`, `notes/check-1-report.md`, `notes/novelty-gate2-watch-2.md`, and cached primary source `tools/.arxiv_cache/eprint/1310.1930.src`)
- **Round:** 2 (re-audit after Round 1 `FAIL — REPAIRABLE` on `verify.py` Suite 3)
- **Verdict:** **`PASS`**

---

## 1. Round 2 Verification of Repairs

Both interval-arithmetic rigor bugs and the minor cleanup in `verify.py` from Round 1 have been repaired cleanly and accurately:

1. **`verify.py` L512–522 (`apply_encl` certified Taylor tail bound):** Fixed — now computes `next_hi = mat_vec(M, cur_hi)` ($= M^{M_{\mathrm{deg}}+1} w_{\mathrm{hi}}$), verifies `ratio = h * R / (M_deg + 2) < 1`, and uses the exact geometric series upper bound $\mathrm{tail} = \frac{\mathrm{coef}\cdot h}{M_{\mathrm{deg}}+1}\cdot \frac{\max(\mathrm{next\_hi})}{1 - \mathrm{ratio}}$, rigorously enclosing the full tail $\sum_{m=M_{\mathrm{deg}}+1}^\infty \frac{h^m}{m!}\|M^m w_{\mathrm{hi}}\|_\infty$.
2. **`verify.py` L584–586 (`L_hi` sign-split denominator):** Fixed — now sets `z_den = mkf(z_hi, SCALE) if Q_lo >= mkf(0) else mkf(z_lo, SCALE)` before dividing `Q_lo`, restoring sound interval arithmetic even when `Q_lo < 0` (as occurs on all 20 steps of `K2_j2`).
3. **Minor cleanups:** `verify.py` L308 simplified to `(1 + adj[u][u]) - 2 * adj[u][v] + (1 + adj[v][v])`; `PROOF.md` L191 matches `SCALE = 10 ** 18`.

Re-ran `.venv/bin/python -B -W error -u targets/vlassis-jungers-1310.1930-continuous-switched-stab/verify.py` → exit `0` (`ALL VERIFICATION SUITES PASS`: Suites 1–4, 540 `dL` identities, 9 Hurwitz factorizations, 3 SPD Lyapunov solves, 5×20 certified Taylor trajectory enclosures, 3 tamper controls) and external AST check (`AST_CHECK: []`, zero floats/complex/Div/float-libs).

---

## 2. Line-by-Line Proof & Exact-Statement Summary (`PROOF.md` L1–191)

- **Exact verbatim match (`CHARTER.md` L15):** Directly inspected `tools/.arxiv_cache/eprint/1310.1930.src` (584 lines). Problem `[Stabilizability]` (L141–143), `Table \ref{table-recap}` unique `?` cell (L157–170), $j \ge 2$ (L191), `Corollary \ref{cor-fcstabilizability}` / `eq-fcstabilizability` (L309–322), and `\begin{conj}` (L329–331) match `TARGET.md` and `PROOF.md` verbatim. Both assertions of `Conjecture 1` are unconditionally proved.
- **Lemma 1 (Motzkin–Straus, L35–51):** Compactness of $\Delta_n$, support-minimal minimizer $y^*$, exact edge-flatness $(e_u - e_v)^\top(I_n+C)(e_u-e_v) = 1 - 1 - 1 + 1 = 0$, both $\gamma \ge 0$ and $\gamma < 0$ cases, Cauchy–Schwarz on independent set $S$ ($1 \le |S| \le j - 1$). Airtight.
- **Lemma 2 (Positivity, L53–63):** Shift $\tilde x(t) = e^t x(t)$, $B_{\pi(t)} + I_{n+1} \ge 0$ (since $a \in (0, 1]$), exact Picard factorial bound $\|\tilde x^{(k+1)}(t) - \tilde x^{(k)}(t)\|_\infty \le (Mt)^{k+1}/(k+1)!$ (using $\|e_{n+1}\|_\infty = 1$), and $\frac{d}{dt}(e^{at}z(t)) = e^{at}\pi(t)^\top u(t) \ge 0$ a.e. giving $z(t) \ge e^{-at} > 0$. Airtight.
- **Theorem 1 (`(1) <=> (2) => (3) => (4) => (5) => (1)`, L69–171):**
  - `(1) => (2)` & `(2) => (1)` (L73–83): Exact quadratic factor $p(\lambda) = \lambda^2 + (1+a)\lambda + (a - \pi^\top(I_n+C)\pi)$; $p(-1) = -\pi^\top(I_n+C)\pi \le -1/n < 0$, so every root of $p$ yields an eigenvector $((I_n+C)\pi, 1+\lambda) \neq 0$ of $B_\pi$, forcing $p(0) > 0 \iff Q(\pi) < 0 \implies \alpha(\mathcal{G}) \ge j$. Airtight.
  - `(1) => (3)` (Chattering via $P_L$, L85–111): Verified every constant — $K \ge 1$, $P_L \succ 0$ solving $B_\pi^\top P_L + P_L B_\pi = -I_{n+1}$, multinomial expansion $\|R(\delta)\|_2 \le e(kK\delta)^2$ for $kK\delta \le 1$, $\|E(\delta)\|_2 \le c_1(kK\delta)^2(1 + 4e + e^2)$, explicit $\delta$ giving $\|E(\delta)\|_2 \le k\delta/2$ and $\rho = 1 - k\delta/(2c_1) \in [\frac{1}{2}, 1)$, Grönwall factor $e^{rK} \le e$. Airtight.
  - `(5) => (1)` (Exact Lyapunov invariant, L113–171): Bottom-row projection (for open-loop $\sigma$) & Filippov measurable selection (for $\dot x \in Px$); filtered state $f(t) = e^{-t}\int_0^t e^r \pi(r) z(r)\,dr \ge 0$ with $u(t) = (I_n+C)f(t)$; smoothness on compact subsets of $\mathbb{R}^n \times (0, \infty)$ + $z(t) \ge e^{-aT} > 0$ ensuring local AC of $L(t) = s(t) + \frac{z(t)}{a} - \frac{Q(f(t))}{2az(t)}$ and a.e. chain rule; exact identity $\dot L = \frac{Q}{2az}(2 + \frac{\dot z}{z}) \ge \frac{2-a}{2az} Q \ge 0$ a.e.; FTC yielding $s(t) + (j-1)z(t) \ge L(t) \ge j-1$ and $\|x(t)\|_1 \ge 1$ for all $t \ge 0$. Airtight.
- **Corollary 2 (L175–179) & Exactness Remark §5 (L183–185):** Bit complexity $O(n^3)$ verified exact; integer rescaling $\widehat A_i = (j-1)A_i$ preserves Metzler structure and rescales time $\tau = (j-1)t$; equilibrium $(f^*, z^*) = (\frac{1}{j}\mathbf{1}_S, \frac{j-1}{j})$ attains $Q(f^*) = 0$ and $L^* = j - 1$.

---

## 3. Independent Blind Zero-Float Verification

Script written from scratch at `/Users/kolin/.gemini/antigravity/brain/d34eb06a-aa28-4481-97dc-4f15e53bf7fc/scratch/audit_vj13.py` (pure stdlib `int`/`Fraction`, zero floats, zero `ast.Div`):
- **Test 1:** 500 exact `Fraction` verifications of $\dot L$ identity (4) & inequalities across `K2_j2`, `K4_j2`, `C5_j3`, and Grötzsch $M_4$ ($n=11, \alpha=5, j=6$) including boundary $f = 0, z = 10^{-6}$ and extreme regimes.
- **Test 2:** Certified scale-$10^{24}$ Taylor interval enclosures on `K2_j2`, `C5_j3`, and `K10_j10` verifying both `L_lo` and `L_hi` stay $\ge j-1$ (within $10^{-12}$ width) and $\|x(t)\|_1 \ge 1$.
- **Test 3:** Exact rational Lyapunov solve & certified monodromy contraction $P_L - M(\delta)^\top P_L M(\delta) - \frac{1}{100} I \succ 0$ on YES-case `C5` ($j=2, \delta=1/50$).
- **Test 4:** Self AST check passed.

**Ready for Gate 3 novelty audit** (independent of Gate 2 `watch-2`).
