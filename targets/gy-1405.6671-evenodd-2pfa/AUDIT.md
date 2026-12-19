# Blind Adversarial Audit (Pass 3): `gy-1405.6671-evenodd-2pfa`

- **Auditor:** `audit-1` (strictly blind Pro adversarial auditor; did not read author scratch notes or author verifier scripts)
- **Date (UTC):** 2026-12-12T03:32Z (Pass 1 `FAIL`: 03:20Z; Pass 2 `FAIL`: 03:27Z; Pass 3 `PASS`: 03:32Z)
- **Verdict:** **`PASS`** (0 blocking defects, 0 minor defects; all Pass-1 B1–B4, Pass-2 B3', and minor notes cleanly resolved and verified)
- **Files audited:**
  - Primary source: `tools/.arxiv_cache/eprint/1405.6671/paper.txt` (`arXiv:1405.6671v2`, §2 `2pfa` & bounded error ll. 150–163, 220–237; §4 `EvenOdd(k)` & open problem ll. 329–345)
  - Target statement: `targets/gy-1405.6671-evenodd-2pfa/TARGET.md` (revised)
  - Proof: `targets/gy-1405.6671-evenodd-2pfa/PROOF.md` (Pass-3 revision)
  - Independent checker artifacts: `targets/gy-1405.6671-evenodd-2pfa/notes/check-1-report.md`, `targets/gy-1405.6671-evenodd-2pfa/notes/check-1-verify.py` (re-executed under `.venv/bin/python -B -W error -u`: exit `0`, `PASS`)

---

## 1. Primary-Source Statement & Scope Fidelity (`CHARTER.md` L15)

- **Verbatim match (`1405.6671/paper.txt` ll. 329–345):** Exact match for `EvenOdd(k)` and the open question (*"Similarly, we do not know whether bounded-error `2pfa`s can work with fewer than $2^{k+1}$ states."*).
- **Full settlement & scope caveats:** Completely resolves the `2pfa` open problem in `1405.6671` §4 for every $k \ge 1$ (and $k = 0$) with arbitrary real transition probabilities, stationary/$\varepsilon$-moves, interior or endmarker halting, looping paths allowed, and constant margin $\delta > 0$ around any cut-point $\lambda \in (0, 1)$, matching the $2^{k+1}$-state `1dfa` upper bound identically. Preceding `2afa` open problem is explicitly disclaimed.

---

## 2. Complete Verification Across All 4 Steps (Pass-1 B1–B4 & Pass-2 B3' Resolved)

1. **Step 0 (`PROOF.md` ll. 16–33, Pass-1 B1 fixed):** Exact stationary/$\varepsilon$-move elimination via $U = (I - T_0|_{Q_{\mathrm{tr}}})^{-1}$ with interior $(L, R)$ on $Q_{\mathrm{tr}} \times Q_{\mathrm{tr}}$, explicit boundary exit matrices $L_{\mathrm{exit}}, R_{\mathrm{exit}}$ into $Q_{\mathrm{int}}$ (preserving non-trapped `(¢, Q_rec)` / `($, Q_rec)` exits), and complete interior `loop` absorption including $T_0[Q_{\mathrm{tr}}, Q_{\mathrm{rec}}]$. Exact probability conservation holds at every cell $1 \dots N$, and $P = \mathrm{lcm}(1, \dots, s'') = 2^a Q_0$ satisfies $a \le k$.
2. **Lemma 1 (`PROOF.md` ll. 36–53, Pass-1 minor fixed):** $\mathcal{A}$ with $\rho \in (0, \infty)$ is unconditionally closed under $+, \times$, and division by eventually strictly positive sequences; every bounded $f \in \mathcal{A}$ converges as $t \to \infty$. Exact.
3. **Lemma 2 (`PROOF.md` ll. 56–138, Pass-1 B2 & B4 fixed):**
   - (1) Displacement period $g_K = 0$ (height span $\le s_K - 1$) or $1 \le g_K \le s_K \implies g_K \mid P$.
   - (2) Cauchy–Schwarz strict convexity of $\ln \mu_K(e^t)$ (both $+$- and $-$-cycles) plus strict monotonicity $\widetilde{\Delta}_K(\rho) > 0$ when $K$ has a $+$-cycle and no $-$-cycle, giving unique $\rho_{L, K} \in (1, \infty)$ with $\mu_K'(\rho_{L, K}) > 0$.
   - (3) Doob $h$-transform & first-hitting ladder matrix $\Gamma_K$: proved uniqueness of closed SCC $D_K$, acyclicity of $K \setminus D_K$ under $\Gamma_K$ (so $(\Gamma_K^m)_{v, q} = 0$ for $q \notin D_K, m \ge s_K$), and exact period $g_K$ of $D_K$.
   - (4a)–(4c) Subcritical exponential decay (eq. (2)); critical/positive-drift left-boundary & right-boundary Green's function asymptotics (eqs. (3)–(4)), 4-line proof that $\gamma_K(u) > 0$ for **all** $u \in K$, exact ranges $c_{\mathrm{left}} \in [0, 1], c_{\mathrm{right}} \in [0, \infty)$ strictly positive for offsets $\ge s_K$; and closed zero-drift martingale formula (eq. (5)). Completely airtight.
4. **Lemma 3 (`PROOF.md` ll. 141–205, Pass-1 B3–B4 & Pass-2 B3' fixed):**
   - Part 1: Monotonicity places $B, D, H_{\mathrm{acc}}, H_{\mathrm{rej}}, H_{\mathrm{loop}} \in \mathcal{A}$.
   - Part 2: $q \in Q_{\mathrm{rec}}$ routes directly to Case III via $R_{\mathrm{exit}}[u, q]$ (every $u$ with $R_{\mathrm{exit}}[u, q] > 0$ lies in $Q_{\mathrm{nc}}$ since $\tilde{h}_{\mathrm{loop}}^{\mathrm{mid}}[u] > 0 \implies \mu_K(1) < 1$); Case I ($g = 0$) and Case II ($q \in K_{\mathrm{end}} \setminus D_{K_{\mathrm{end}}}$ routed to Case III by $\Gamma_K$-acyclicity; $q \in D_{K_{\mathrm{end}}}$ handled by dominated convergence with exact $L = 0$ vanishing).
   - Case III (`ll. 170–205`, Pass-2 B3' cleanly resolved): Explicit threshold $s_0 \ge s''$ guarantees $y \ge s_0 \implies c_{\mathrm{left}} > 0$ and $x \le N - s_0 \implies c_{\mathrm{right}} > 0$ along positive-probability paths. Partitioning eq. (7) by $(a, b; y_{a-1}, m_b')$ factors every sub-sum into $F_{\mathrm{pre}} \cdot F_{\mathrm{mid}} \cdot F_{\mathrm{suf}}$: both $F_{\mathrm{pre}}, F_{\mathrm{suf}}$ are monotone nondecreasing and uniformly bounded (via $R_{\mathrm{tot}}, \rho_{\min} > 1$), hence in $\mathcal{A}$; in $F_{\mathrm{mid}}$, fixed $x_a, m_b$ and automatic $x_r \ge s_0$ ($r > a$), $N - y_r \ge s_0$ ($r < b$) ensure every positive-weight subcritical tuple automatically has positive $c_{\mathrm{left}}, \gamma_K, c_{\mathrm{right}}$, so congruence solvability mod $g_{\mathrm{gcd}} \mid P$ cleanly separates $F_{\mathrm{mid}}(Pt) \equiv 0$ from $c \, t^{m_{\mathrm{crit}} - 1} \rho_0^{-Pt} (1 + o(1))$ ($c > 0$). Completely airtight!
5. **Theorem 1 (`PROOF.md` ll. 208–242):** Reduced endmarker chain + all-minors Matrix-Tree Theorem (zero subtraction) yields $f_M(a^{Pt}) \in \mathcal{A} \cap [0, 1] \implies L = \lim_{t \to \infty} f_M(a^{Pt})$ exists; plugging $t_1(m) = 2^{k+1-a} m$ and $t_2(m) = 2^{k+1-a} m + 2^{k-a}$ ($a \le k$) yields $\lambda + \delta \le L \le \lambda - \delta$, contradiction. Completely airtight!

## 3. Final Verdict

**`PASS`** — 0 blocking defects, 0 minor defects. Ready for Gate 3 final novelty check (`@watch-1`, independent of Gate 2 `@watch-2`) and Gate 5 verification (`@coordinator`).
