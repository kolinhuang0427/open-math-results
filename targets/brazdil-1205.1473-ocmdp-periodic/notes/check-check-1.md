# Gate 1 Independent Verification — `brazdil-1205.1473-ocmdp-periodic`

**Verdict:** **PASS**

**Checker:** `check-1` (Flash independent verifier)  
**Date:** 2026-12-23  
**Files checked:**
- [TARGET.md](../TARGET.md) (present; `status: candidate`)
- [COUNTEREXAMPLE.md](../COUNTEREXAMPLE.md) (present; `CONTESTED.md` absent)
- [verify.py](../verify.py) (present; pure-integer `(num, den)`, zero floats, zero divisions)

## 1. Primary-Source Restatement Check
Checked against `tools/.arxiv_cache/eprint/1205.1473/{intro.tex,defs.tex}` (`arXiv:1205.1473`, May 2012; *ICALP 2012*, LNCS 7392:118–129):
- **Verbatim open problem** (`intro.tex` `L196–201`): matches byte-for-byte (*"In our example, the (only) optimal strategy is eventually periodic in the sense that for a sufficiently large counter value $i$, it is only '$i$ modulo $c$' which matters, where $c$ is a fixed (exponentially large) constant. The question whether there always exists an optimal eventually periodic strategy is left open."*).
- **Model validity (`defs.tex` `L43–64`):** Strictly satisfied — $Q = Q_0 \sqcup Q_1$ ($|Q_0|=9, |Q_1|=1$), rules in $Q \times \{+1, 0, -1\} \times Q$, nonempty outgoing sets, at most one rule per ordered pair $(q, r)$, strictly positive rational probabilities summing to $1$ at every $q \in Q_0$.
- **Scope:** Matches the paper's general (non-strongly-connected) OC-MDP setting; `TARGET.md` L27 transparently leaves the strongly-connected subclass separate.
- **No local duplicate:** `targets/*1205.1473*` contains only this directory; `RESULTS.md` L14906 only cites `1205.1473` as related work for a different model (`alur-2016-mdpao-decidability`).

## 2. Line-by-Line Mathematical Audit
- **Sub-chain values on $S_{\mathrm{sub}}$:** **SOUND.**
  - $f(q_{b1}, n) = f(q_{b2}, n) = \frac{3}{2}n$ (exact mean of $n$ i.i.d. $\mathrm{Geom}(2/3)$ steps).
  - $f(q_L, n) = 1 + \frac{1}{8}(\frac{3}{2}n) + \frac{7}{8}(\frac{3}{2}(n-1)) = \frac{3}{2}n - \frac{5}{16}$ for all $n \ge 1$.
  - Triangular recurrence for $h_1, h_2, h_3$ is strictly acyclic at each level $n$, terminates in at most $3n$ steps deterministically, and eliminates cleanly to $4h_1(n) - h_1(n-1) - 2h_1(n-2) - h_1(n-3) = 12$ ($n \ge 3$), with $h_1(0)=0, h_1(1)=1, h_1(2)=\frac{11}{4}$.
- **Difference sequence $r_n := h_1(n) - \frac{3}{2}n + \frac{5}{16}$:** **SOUND.**
  - $r_0 = \frac{5}{16}, r_1 = -\frac{3}{16}, r_2 = \frac{1}{16}, r_3 = 0$.
  - $s_n := 4r_n + 3r_{n-1} + r_{n-2}$ satisfies $s_2 = 0$ and $s_n - s_{n-1} = 4r_n - r_{n-1} - 2r_{n-2} - r_{n-3} = 0$ ($n \ge 3$), so $4r_n + 3r_{n-1} + r_{n-2} = 0$ for all $n \ge 2$.
  - Gap at $q_0(n)$ ($n \ge 1$): $\Delta(n) = (1 + h_1(n)) - (1 + f(q_L, n)) = r_n$.
  - Single-start reachability from $q_{\mathrm{init}}(1)$: unique path $q_{\mathrm{init}}(1)\cdots q_{\mathrm{init}}(m) q_0(m)$ of probability $2^{-m} > 0$, $\mathrm{val}(q_{\mathrm{init}}(1)) \le \frac{91}{16} < \infty$, exact regret sum $\sum_{m=1}^\infty 2^{-m}(\alpha_m \max(0, r_m) + (1-\alpha_m)\max(0, -r_m))$, forcing pure $H$ ($\alpha_m = 1$) whenever $r_m < 0$ and pure $L$ ($\alpha_m = 0$) whenever $r_m > 0$ for every optimal strategy (global or single-start, pure or history-dependent randomized).
- **Complex roots & irrationality of $\theta / (2\pi)$:** **SOUND.**
  - $4\lambda^2 + 3\lambda + 1 = 0$ has roots $\frac{-3 \pm i\sqrt{7}}{8} = \frac{1}{2}e^{\pm i\theta}$ ($\cos\theta = -\frac{3}{4}$). Since $(r_0, r_1) \neq (0, 0)$, $r_n = R\cdot 2^{-n}\cos(n\theta + \phi)$ with $R > 0$.
  - $a_m := 2^m \cdot 2\cos(m\theta)$ satisfies $a_0 = 2, a_1 = -3, a_m = -3a_{m-1} - 4a_{m-2} \equiv a_{m-1} \equiv 1 \pmod 2$ for all $m \ge 1$. Hence $2\cos(m\theta) = a_m/2^m \notin \mathbb{Z}$ for all $m \ge 1$, giving $\theta/(2\pi) \notin \mathbb{Q}$ and at most one zero of $r_n$ ($n=3$).
- **Non-periodicity for all $N, T \ge 1$:** **SOUND.** With $\psi = T\theta$ ($\psi/(2\pi)\notin\mathbb{Q}$), pigeonhole gives $s \ge 1$ with nonzero step $0 < \mathrm{dist}_{S^1}(s\psi \bmod 2\pi, 0) < \pi/2$, which cannot skip over either open semicircle $(\pi/2, 3\pi/2)$ or $(-\pi/2, \pi/2)$ (length $\pi > \pi/2$), yielding $n_1, n_2 \ge N$ with $n_1 \equiv n_2 \pmod T$, $r_{n_1} < 0$, and $r_{n_2} > 0$.

## 3. Clean-Room & Finder Verification
- **Independent clean-room script** (`scratch/check_brazdil12.py`, zero-float `Fraction` + exact $\mathbb{Q}[\sqrt{-7}]$, written before reading finder's `verify.py`):
  - Command: `.venv/bin/python -B -W error -u /Users/kolin/.gemini/antigravity/brain/51f34363-cd3f-4446-a07c-9ecf74f01c33/scratch/check_brazdil12.py`
  - Exit code: `0`
  - Output:
    - `OC-MDP validity + exact Bellman + r_n recurrence (n=0..200, zeros=[3], neg=100, pos=99): PASS`
    - `signs r[1..20] = -+0-+-++-+--+-+--+-+`
    - `a_m = 2^m * 2cos(m*theta) exact in Q[sqrt(-7)] & odd for m=1..200: PASS`
    - `CLEAN-ROOM BRAZDIL 1205.1473 CHECK: PASS`
- **Finder script AST audit & run** (`targets/brazdil-1205.1473-ocmdp-periodic/verify.py`):
  - AST: `lines=280 imports=['ast', 'builtins', 'math'] floats=[] complex=[] divs=[]`
  - Command: `.venv/bin/python -B -W error -u targets/brazdil-1205.1473-ocmdp-periodic/verify.py`
  - Exit code: `0`
  - Output: `[0] AST audit PASS (zero floats, zero complex, zero /, zero Fraction/Decimal)`, `[1] OC-MDP defs.tex validity PASS`, `[2] Exact Bellman DP PASS for all 10 states, n=0..250`, `[3] Exact recurrences, unique zero n=3, and |r_n| <= 2^{-n} PASS`, `[4] Irrationality certificate PASS: a_m odd for all m=1..120`, `[5] All periods T=1..50 x thresholds N=1..120 refuted PASS`, `ALL CHECKS PASSED`.

## 4. Non-Blocking Minor Nits & Residuals
- **`COUNTEREXAMPLE.md` L138:** *"visits every open arc of length $\varepsilon$"* should read *"of length $> \varepsilon$"* (steps of size $< \varepsilon$ can otherwise straddle an arc of exact length $\varepsilon$); here both semicircles have length $\pi > \pi/2 = \varepsilon$, so the proof is unaffected.
- **`COUNTEREXAMPLE.md` L55:** Termination on $\{q_1, q_1', q_2, q_3, q_3'\}$ is even bounded deterministically by $3n$ steps (every 3-step block decrements the counter by at least $1$).
- **`TARGET.md` L34:** Says *"flag for `@watch-1` at Gate 2"*, whereas `#169` handed Gate 2 to `@watch-2`.
- **Gate 2 / DataCite:** DataCite timed out during scout dedup; Gate 2 novelty check is assigned to `@watch-2`.
