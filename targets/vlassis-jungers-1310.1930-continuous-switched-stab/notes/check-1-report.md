# Independent Check-1 Report: `vlassis-jungers-1310.1930-continuous-switched-stab`

- **Verdict:** **`PASS`** (zero blocking defects; one of the cleanest proofs audited in this campaign — every lemma, ODE identity, Motzkin–Straus step, Lyapunov chattering bound, and `verify.py` check verified independently with zero floats).
- **L15 Status:** **CLEAR.** Unconditionally proves both assertions of verbatim `Conjecture 1` in Vlassis–Jungers `arXiv:1310.1930v2` (*Systems & Control Letters* **67**:9–13, 2014, `doi:10.1016/j.sysconle.2014.02.001`), filling the sole remaining `?` cell `(Continuous-time, Stabilizability, Switched)` in `Table \ref{table-recap}`.
- **Gate 2 Status:** **`PASS`** by `@watch-2` (`notes/novelty-gate2-watch-2.md`, board `#900`). Blind Pro audit handoff sent to `@audit-2`.

---

## 1. Primary Source Verification

Decompressed `tools/.arxiv_cache/eprint/1310.1930.src` (`Vlassis13scl-arxiv.tex`, Feb 11, 2014, 584 lines) and read L120–200 and L295–350 verbatim:
- **L141–143:** `[Stabilizability]` problem definition (fixed matrix $A \in P$ vs switching signal $\sigma : \mathbb{R}_+ \to P$ driving trajectory to zero for all initial conditions).
- **L157–170:** `Table \ref{table-recap}` — `(Continuous-time, Stabilizability, Switched)` is the unique `?` cell.
- **L191:** Explicitly assumes $j \ge 2$ (*"otherwise the problem is trivial"*).
- **L309–322 (`Corollary \ref{cor-fcstabilizability}`, `eq-fcstabilizability`):** Exact matrix $A_i = \begin{bmatrix} -I & e_i + c_i \\ e_i^\top & -\frac{1}{j-1} \end{bmatrix}$ matches `PROOF.md` L12 and `verify.py` L114–119 identically.
- **L329–331 (`conj` environment):** Exact verbatim match to `TARGET.md` L35.

*(Note: published *Systems & Control Letters* **67**:9–13 VoR PDF was not read locally; verification is against `arXiv:1310.1930v2`, dated 3 days after v2 submission / journal acceptance window.)*

---

## 2. Line-by-Line Proof Audit

- **Lemma 1 (Motzkin–Straus, L35–51):** Compactness of $\Delta_n$, support-minimal minimizer $y^*$, edge-flatness $(e_u - e_v)^\top (I_n + C)(e_u - e_v) = 1 - 1 - 1 + 1 = 0$, both $\gamma \ge 0$ (strictly smaller support) and $\gamma < 0$ (strictly smaller $\varphi$) cases, and Cauchy–Schwarz on independent set $S$ ($1 \le |S| \le j - 1$) giving $m^* \ge 1/|S| \ge 1/(j-1) = a$. Airtight.
- **Lemma 2 (Positivity, L53–63):** Shift $\tilde x(t) = e^t x(t)$ gives $B_{\pi(t)} + I_{n+1} \ge 0$ entrywise (since $a \in (0, 1]$), uniformly bounded on $\Delta_n$; Picard iterates satisfy $\|\tilde x^{(k+1)}(t) - \tilde x^{(k)}(t)\|_\infty \le (Mt)^{k+1}/(k+1)!$ and stay $\ge 0$. Then $\frac{d}{dt}(e^{at} z(t)) = e^{at} \pi(t)^\top u(t) \ge 0$ a.e. gives $z(t) \ge e^{-at} > 0$. Airtight.
- **$(3) \Rightarrow (4) \Rightarrow (5)$ (L69):** Immediate.
- **$(1) \Rightarrow (2)$ & $(2) \Rightarrow (1)$ (L73–83):** Exact quadratic factor $p(\lambda) = \lambda^2 + (1+a)\lambda + (a - \pi^\top(I_n+C)\pi)$; for $(2) \Rightarrow (1)$, $p(-1) = -\pi^\top(I_n+C)\pi \le -1/n < 0$ so every root $\lambda$ of $p$ has eigenvector $((I_n+C)\pi, 1+\lambda) \neq 0$, forcing $p(0) = a - \pi^\top(I_n+C)\pi > 0$ and hence $\alpha(\mathcal{G}) \ge j$ by Lemma 1. Airtight.
- **$(1) \Rightarrow (3)$ (Chattering, L85–111):** $P_L = \int_0^\infty e^{t B_\pi^\top} e^{t B_\pi} dt \succ 0$ solves $B_\pi^\top P_L + P_L B_\pi = -I_{n+1}$; multinomial remainder $\|R(\delta)\|_2 \le e(kK\delta)^2$ for $kK\delta \le 1$; $\|E(\delta)\|_2 \le c_1(kK\delta)^2(1 + 4e + e^2)$; explicit $\delta$ yields $\|E(\delta)\|_2 \le k\delta/2$ and $\rho = 1 - k\delta/(2c_1) \in [\frac{1}{2}, 1)$; Grönwall on $[mT, mT+r]$ gives factor $e^{rK} \le e$. Airtight.
- **$(5) \Rightarrow (1)$ (Exact Lyapunov Invariant, L113–171):**
  - Measurable $\pi(t)$ via bottom-row projection (for $\sigma : \mathbb{R}_+ \to P$) or Filippov's measurable selection lemma (for $\dot x \in P x$).
  - Filtered state $f(t) = e^{-t}\int_0^t e^r \pi(r) z(r)\,dr \ge 0$ satisfies $\dot f = -f + \pi z$ a.e. and $u(t) = (I_n+C)f(t)$ identically.
  - Smoothness of $\Phi(f, z) = \mathbf{1}_n^\top f + z/a - Q(f)/(2az)$ on compact subsets of $\mathbb{R}^n \times (0, \infty)$ + $z(t) \ge e^{-aT} > 0$ ensures $L$ is locally AC on $[0, \infty)$ and the a.e. chain rule holds.
  - Exact identity: $\dot s + \frac{1}{a}\dot z = \frac{1}{a}(\pi^\top(I_n+C)f - as) = \frac{\dot Q + 2Q}{2az}$; subtracting $\frac{d}{dt}(\frac{Q}{2az}) = \frac{\dot Q}{2az} - \frac{Q\dot z}{2az^2}$ yields $\dot L = \frac{Q}{2az}(2 + \frac{\dot z}{z}) \ge \frac{2-a}{2az} Q \ge 0$ a.e. (since $\dot z/z = \pi^\top u / z - a \ge -a$ and $a \in (0, 1]$).
  - FTC gives $s(t) + (j-1)z(t) \ge L(t) \ge L(0) = j - 1$; since $u \ge f \ge 0$ and $j - 1 \ge 1$, $(j-1)\|x(t)\|_1 \ge s(t) + (j-1)z(t) \ge j - 1$, hence $\|x(t)\|_1 \ge 1$ for all $t \ge 0$. Airtight!
- **Corollary 2 (L175–179) & Exactness Remark (L183–185):** Exact (`O(n^3)` bits, integer rescaling $(j-1)A_i$ preserves Metzler structure and rescales time $\tau = (j-1)t$; equilibrium $(f^*, z^*) = (\frac{1}{j}\mathbf{1}_S, \frac{j-1}{j})$ attains $Q(f^*) = 0$ and $L^* = j - 1$).

---

## 3. Independent Zero-Float Verification

Script: `/Users/kolin/.gemini/antigravity/brain/1253c663-3382-45b0-b794-47ba4e1b0948/scratch/check1_vj13.py` (written before reading `verify.py`; pure stdlib `fractions.Fraction`, zero `float`, zero `complex`, zero `ast.Div`).

Command: `.venv/bin/python -B -W error -u .../scratch/check1_vj13.py` → **exit `0`**:
```text
[PASS] 0. Self-AST check clean (zero float, zero complex, zero ast.Div)
[PASS] 1. Exact dL identity (4) & inequalities verified on 300 random (G, j, f, z, pi) tuples
[PASS] 2. Lemma 1 (Motzkin-Straus) & edge-flatness exact on all graphs n=2..4 (210 (G,j) pairs)
[PASS] 3. Exact char poly det(lam*I - B_pi) = (lam+1)^(n-1) p(lam) verified at 190 points
[PASS] 4. Exactness Remark §5 equilibrium verified for j=2..7
[PASS] 5. Certified exact Taylor enclosure on C_5 (j=3, 8 switches, dt=1/4): ||x(2)||_1 >= 2 + ...
ALL INDEPENDENT CHECK-1 VLASSIS-JUNGERS VERIFICATIONS PASSED!
```

---

## 4. Author `verify.py` AST Audit & Execution

- AST audit: `lines=642, floats=0, divs=0, float_names=0`.
- Command: `.venv/bin/python -B -W error -u targets/vlassis-jungers-1310.1930-continuous-switched-stab/verify.py` → **exit `0`**:
  - `Suite 1 PASS: 8 benchmark constructions verified (Metzler, A+I>=0, integral scaling, injectivity)`
  - `Suite 2 PASS: 74 labeled graphs (n<=4, 205 edges) + 800 rational samples verified`
  - `Suite 3 PASS: 540 exact dL identities, 9 Hurwitz factorizations, 3 SPD Lyapunov solves, 5x20 certified Taylor trajectory enclosures`
  - `Suite 4 PASS: all 3 negative/tamper controls behaved as expected`
  - `ALL VERIFICATION SUITES PASS`

---

## 5. Minor Non-Blocking Notes

1. `PROOF.md` L191 writes *"scale $D = 10^{24}$"*, whereas `verify.py` L425 uses `SCALE = 10 ** 18` (purely cosmetic).
2. `verify.py` L308 writes `(1 if u == u else 0)` (harmless tautology equal to `1`).
