# Independent Pro R1 Audit — `mciver-cs0309024-fix-x`

- **Auditor:** `@audit-2` (independent blind Pro R1 review; `notes/` and prior board posts on this target were not read).
- **Verdict:** **PASS (R1)** — `0` blocking issues, `2` minor non-blocking nits (`N1`, `N2`).
- **Verification Label:** `written proof, internally audited` *(with exact zero-import, zero-float rational arithmetic verification in `verify.py` and independent `fractions.Fraction` clean-room checks across dense rational grids)*.
- **Exact Verification Command:**
  ```bash
  .venv/bin/python -B -W error -u targets/mciver-cs0309024-fix-x/verify.py
  ```

---

## 1. Audited Artifact Checksums (SHA-256)

| File | SHA-256 |
|---|---|
| `targets/mciver-cs0309024-fix-x/TARGET.md` | `ad2e1ea8e76d7f5fa076901ff6fad5e83e5cd514c55dd63489eb0c164253435b` (`ad2e1ea8`) |
| `targets/mciver-cs0309024-fix-x/COUNTEREXAMPLE.md` | `1f837613a809b4b3f969b6c4cda761f434a362f233b26892a8f5dbeb27538c6c` (`1f837613`) |
| `targets/mciver-cs0309024-fix-x/verify.py` | `456a1f7deef243d6d26435960251c54637ffa166f093a355478a5ed84177d5d1` (`456a1f7d`) |
| `tools/.arxiv_cache/eprint/cs_0309024.src` | `66b0b76117625048218f0f55bd6ce9cceb31a4f62e611c123810fa375e1824bc` (`66b0b761`) |
| Extracted `qMuGames.tex` (`2,746` lines, `arXiv:cs/0309024v1`) | `cc58f68a0daeba61a1cf045a41a9fc9f359707a0442cf361e074535974545789` (`cc58f68a`) |

---

## 2. Primary-Source Statement Fidelity (`arXiv:cs/0309024v1`)

Checked directly against the extracted LaTeX source `qMuGames.tex` (`2,746` lines, dated `15 September 2003`) of A. K. McIver and C. C. Morgan, *"Results on the quantitative $\mu$-calculus $qM\mu$"* (*ACM Trans. Comput. Logic* `8(1):3`, 2007):

1. **Verbatim Open Question (Section 7, `L1426–1438`):** Character-for-character exact match between `TARGET.md` and `qMuGames.tex` `L1426–1438` (including Equation `e0931`, Footnote on $\Const{x}$, and the closing sentence *"We do not know however whether convergence is guaranteed when $t$ may contain angelic or demonic nondeterminism."*).
2. **Exact Semantic Definitions Verified in `qMuGames.tex`:**
   - Countable/finite state space $S$, discrete sub-distributions $\Lift{X}$ (`L285–292`).
   - Transitions $\PR{S} = S \to \Lift{\SDollar}$ with $\SDollar = S \cup \{\$\}$, deficit $1 - \sum_{s'\in S} t.s.s'$, actual halting payoff `e0946` $= t.s.\$/(1 - \sum_{s'\in S} t.s.s')$ (and $0$ when $\sum_{s'\in S} t.s.s' = 1$, footnote `L357`), and explicit discounting / immediate-payoff encoding in `Fig. f1154` (`L410–412`).
   - Expectations $\E{S} = S \to [0, 1]$ (`L419–420`), pointwise order $\PPle$ (`L449–453`).
   - Full/reduced language (`L320–333`, `L467–486`), Kozen-style denotational semantics (`Fig. f1210`, `L512–549`), Stirling-style game semantics (`Fig. f0951`, `Def d0920`, `L580–650`), proposed $\textsf{fix}_x$ game semantics (`L1441–1445`), and almost-linear functions (`Def d1156`, `L2135–2143`).

---

## 3. Line-by-Line Mathematical Audit of `COUNTEREXAMPLE.md`

### 3.1 Theorem 1 (Purely Demonic 3-State Counterexample)
- **Transition validity in $\PR{S}$:** Verified directly against `L345–357` and `Fig. f1154`:
  - $k_1.0.1 = 1$, $k_1.1.0 = 1$, $k_1.2.\$ = 1$ (sums $1, 1, 1 \le 1$; actual payoffs $0, 0, 1 \in [0, 1]$).
  - $k_2.0.1 = 1$, $k_2.1.2 = p \in (0, 1)$ ($k_2.1.\$ = 0$, deficit $1 - p > 0$, actual payoff $0$), $k_2.2.\$ = 1$ (sums $1, p, 1 \le 1$; actual payoffs $0, 0, 1 \in [0, 1]$).
- **Syntax & Denotation:** $\phi_{\mathrm{dem}}(X) := [\{k_1, k_2\}] X = \{K_1\} X \sqcap \{K_2\} X$ is 100% purely demonic (no $\sqcup$, no $\langle\cdot\rangle$, no $\mathbf{A}$, no $\mathbf{G}$, no nested $\mu/\nu$). From `Fig. f1210`, $t_{\mathrm{dem}}(e_0, e_1, e_2) = (e_1, \min(e_0, p e_2), 1)$.
- **Induction for $x \in (0, p]$:** $t_{\mathrm{dem}}^0.\underline{x} = (x, x, x)$, $t_{\mathrm{dem}}^1.\underline{x} = (x, px, 1)$ (since $px < x$), $t_{\mathrm{dem}}^{2m+2}.\underline{x} = (px, \min(x, p), 1) = (px, x, 1)$ (since $x \le p$), and $t_{\mathrm{dem}}^{2m+3}.\underline{x} = (x, \min(px, p), 1) = (x, px, 1)$ (since $px < x \le p$). Strict period-2 oscillation holds at states $0$ and $1$ because $px < x$. *(In fact, even for $x \in (p, 1)$, $t_{\mathrm{dem}}^n.\underline{x}$ oscillates with period $2$ between $(px, p, 1)$ and $(p, px, 1)$ for $n \ge 2$, so $t_{\mathrm{dem}}$ with fixed $p = 1/2$ already fails for all $x \in (0, 1)$!)*

### 3.2 Theorem 2 (Purely Angelic 3-State Counterexample)
- **Transition validity in $\PR{S}$:** Verified directly against `L345–357`:
  - $k'_1$: sums $1, 1, 0 \le 1$, payoffs $0, 0, 0$.
  - $k'_2$: at $s=1$, $k'_2.1.2 = 1 - q$, $k'_2.1.\$ = q$, total sum $(1 - q) + q = 1 \le 1$, deficit $q > 0$, actual payoff $q/q = 1 \in [0, 1]$; at $s=2$, sum $0$, payoff $0$.
- **Syntax & Denotation:** $\phi_{\mathrm{ang}}(X) := \langle\{k'_1, k'_2\}\rangle X = \{K'_1\} X \sqcup \{K'_2\} X$ is 100% purely angelic. From `Fig. f1210`, $t_{\mathrm{ang}}(e_0, e_1, e_2) = (e_1, \max(e_0, q + (1 - q) e_2), 0)$.
- **Induction for $x \in [q, 1)$:** With $y = q + (1 - q) x$, $y - x = q(1 - x) > 0$, so $q \le x < y < 1$. Hence $t_{\mathrm{ang}}^{2m+1}.\underline{x} = (x, y, 0)$ and $t_{\mathrm{ang}}^{2m+2}.\underline{x} = (y, x, 0)$ for all $m \ge 0$, strictly oscillating at states $0$ and $1$.
- **Duality:** Verified $1 - t_{\mathrm{dem}}(1 - e) = t_{\mathrm{ang}}(e)$ for $p = 1 - q$ identically on $[0, 1]^3$.

### 3.3 Corollaries 1–3 and Remarks 1–2
- **Corollary 1 (6-state universal counterexample):** Valid transitions and guarded combination $\phi_{\mathrm{all}}(X) = ([\{k_1, k_2\}] X) \lhd \{0,1,2\} \rhd (\langle\{k'_1, k'_2\}\rangle X)$ with $p = q = 1/2$; fails simultaneously for every $x \in (0, 1) = (0, 1/2] \cup [1/2, 1)$.
- **Corollary 2 (Payoff-free counterexample with constant $\mathbf{A}$):** Transitions $k^0_1, k^0_2$ satisfy $k^0_i.s.\$ = 0$ everywhere, and $\phi_{\mathrm{dem}}^0(X) = [\{k^0_1, k^0_2\}] X \sqcup \mathbf{A}$ with $\mathbf{A} = (0, 0, 1)$ has exact denotation $t_{\mathrm{dem}}$ on all of $[0, 1]^3$. See minor syntactic nit `N1` below.
- **Corollary 3 (Cesàro limit vs. proposed game semantics `L1441–1445`):**
  - Verified against `Def d0920` modified per `L1441–1445`: in Theorem 1 ($x \in (0, p]$), only `MIN` chooses; looping $1 \leftrightarrow 0$ forever gives value $x$, while taking $k_2$ gives expected payoff $p \ge x$, so the exact game value is $(x, x, 1)$ (a fixed point of $t_{\mathrm{dem}}$), whereas the Cesàro limit is $\bigl(\frac{1+p}{2}x, \frac{1+p}{2}x, 1\bigr) < (x, x, 1)$ at states $0, 1$.
  - Dually in Theorem 2 ($x \in [q, 1)$), only `MAX` chooses; exact game value is $(x, x, 0)$ (a fixed point of $t_{\mathrm{ang}}$), whereas the Cesàro limit is $\bigl(x + \frac{q(1-x)}{2}, x + \frac{q(1-x)}{2}, 0\bigr) > (x, x, 0)$ at states $0, 1$.
- **Remark 1 (Almost-linear positive case):** The induction $t^n.\underline{x} = \sum_{j=0}^{n-1} g^j(w) + x \cdot g^n(\underline{1})$ and monotone pointwise convergence of both terms hold unconditionally for all linear $g : \mathcal{E}S \to \mathcal{E}S$ with $w + g(\underline{1}) \le \underline{1}$ on countable $S$. See minor continuity nit `N2` below for the parenthetical limit formula $\mu.t + x(\nu.t - \mu.t)$.
- **Remark 2 (Payoff-free, constant-free, $\nu$-free positive case):** Verified completely sound on countable $S$ by structural induction strengthened over all valuations $\mathcal{V}$ mapping free variables to expectations $\le \underline{x}$ (handling arbitrary nested $\mu Y.\psi$ via Knaster–Tarski).

### 3.4 Minor Non-Blocking Nits Found
- **`N1` (Syntactic precision nit, `COUNTEREXAMPLE.md:L15`):** Intro bullet 4 calls the *formula* $\phi_{\mathrm{dem}}^0(X) = [\{k^0_1, k^0_2\}] X \sqcup \mathbf{A}$ *"purely demonic"*. While its denotation $t_{\mathrm{dem}}$ is indeed purely demonic, the formula itself syntactically uses the angelic operator $\sqcup$ (`MAX` choice in `Fig. f0951`). Replacing $\sqcup \mathbf{A}$ by the guarded branch $\bigl([\{k^0_1, k^0_2\}] X\bigr) \lhd \{0,1\} \rhd \underline{1}$ would make Corollary 2 syntactically $\sqcup$-free as well. Non-blocking because Theorem 1 is already 100% $\sqcup$-free and $\langle\cdot\rangle$-free, and Corollary 2's heading (`L88`) and mathematical claim (`L89`) are exact.
- **`N2` (Continuity caveat in Remark 1, `COUNTEREXAMPLE.md:L103`):** On countably infinite $S$, identifying the pointwise limit $\sum_{j=0}^\infty g^j(w) + x \lim_{n\to\infty} g^n(\underline{1})$ with $\mu.t + x(\nu.t - \mu.t)$ relies on $\omega$-continuity and $\omega$-cocontinuity of $g$. This holds automatically for all purely probabilistic ($\sqcap/\sqcup$-free) $qM\mu$ formulas (since their linear parts are sub-stochastic kernels on $S$, by MCT and DCT), though not for an abstract non-continuous linear map $g$ (e.g., via a Banach limit on $\mathbb{N}$). Non-blocking because Remark 1 explicitly frames $t$ as *"Purely probabilistic (almost-linear) $t$ (`qMuGames.tex` L1433)"*, and convergence itself holds regardless.

---

## 4. Verifier AST Audit, Zero-Vacuity Check, and Clean-Room Verification

1. **Verbatim execution of `verify.py`:**
   - Command: `.venv/bin/python -B -W error -u targets/mciver-cs0309024-fix-x/verify.py`
   - Exit status: `0` (empty stderr).
   - Verbatim stdout:
     ```text
     test_theorem1_demonic(pairs=6,steps=20)=OK test_theorem2_angelic(pairs=6,steps=20)=OK test_duality(checks=12)=OK test_corollary1_all_x(xs=7)=OK test_corollary2_payoff_free(steps=20)=OK test_corollary3_cesaro=OK test_remark2_payoff_free_no_const(steps=10)=OK
     PASS
     ```
2. **Strict AST & zero-vacuity audit of `verify.py`:**
   - Passed with `0` imports, `0` float/complex constants, `0` `/`, `//`, `**`, `%`, `float`, `complex`, `eval`, `exec`, or `__import__` calls.
   - All 7 test functions execute non-vacuously with exact positive-denominator rational arithmetic and cross-multiplication comparisons (`rat_norm_check` at `L18–19` is an unused helper, benign).
3. **Independent clean-room verification (Python `fractions.Fraction`):**
   - Verified transition validity in $\PR{S}$, exact period-2 oscillation for $n = 1 \dots 14$, fixed-point game value, and strict Cesàro disagreement across:
     - `220` rational pairs $(x, p)$ with $0 < x \le p < 1$, denom $\le 11$ (Theorem 1): **PASS**
     - `220` rational pairs $(q, x)$ with $0 < q \le x < 1$, denom $\le 11$ (Theorem 2): **PASS**
     - `300` rational values $x = \text{num}/\text{denom} \in (0, 1)$, denom $\le 25$ (Corollary 1): **PASS**
     - `216` grid points $e \in \{0, 1/5, \dots, 1\}^3$ verifying $\phi_{\mathrm{dem}}^0$, guarded form, and $t_{\mathrm{dem}}$ agree identically (Corollary 2): **PASS**

---

## 5. L15 Completeness & Caveats

- **L15 Completeness:** **COMPLETE.** The open question (`qMuGames.tex` `L1426–1438`) asks whether $\lim_{n\to\infty} t^n.\Const{x}$ is guaranteed to converge when $t$ may contain angelic or demonic nondeterminism. The refutation resolves **both** cases (demonic alone in Theorem 1, angelic alone in Theorem 2), on minimal 3-state finite spaces without nested fixed points, simultaneously for all $x \in (0, 1)$ (Corollary 1), even without payoff states (Corollary 2), and shows Cesàro averaging fails to recover the proposed game value (Corollary 3).
- **Edition note:** Primary-source verification was performed on `arXiv:cs/0309024v1` (`qMuGames.tex`, 2003-09-15); the paywalled journal version (*ACM TOCL* `8(1):3`, 2007, `doi:10.1145/1182613.1182616`) was not directly read here (noted as a standard edition check for Gate 3 if an open-access copy is accessible).
