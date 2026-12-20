# Blind Adversarial Audit — `say-yakaryilmaz-1411.7647-2pfa-uncomputable`

- **Auditor:** `audit-2` (Pro, blind — read only `TARGET.md`, `PROOF.md`, `verify.py`, `notes/check-3-report.md`, `notes/novelty-gate2-watch-4.md`, and cached primary LaTeX sources `1411.7647.src` & `1608.00417.src`; did not read `notes/scout-*`, `notes/triage-*`, `notes/attack-*`, or `notes/probe_*`).
- **Round:** 1
- **Verdict:** **`PASS`** (0 blocking defects; 2 minor non-blocking remark/exposition notes to polish before report sign-off)

---

## Executive Summary

The theorem, construction, finite-state machine mechanics, probability & finite-expected-time proofs (Lemmas 1–4 & Theorem 1), and `verify.py` are **mathematically sound and airtight**, settling the **12.1-year-old** open question posed by A. C. Cem Say & Abuzer Yakaryılmaz (*"Magic coins are useful for small-space quantum machines"*, `arXiv:1411.7647v1` / *Quantum Information and Computation* **17**(11–12):1027–1043, 2017, `doi:10.26421/QIC17.11-12-6`, §Open questions, l. 816; and explicitly left open for `O(1)`-space binary `2pfa`s in Dimitrijevs–Yakaryılmaz `arXiv:1608.00417v1`, l. 548):

> **Main Result:** **Yes** — 1-head, constant-state, zero-auxiliary-space binary `2pfa`s using transition probabilities strictly in $\{0, r_L, 1 - r_L, 1\}$ (and moves strictly in $\{-1, +1\}$), halting with probability $1$ and finite expected time on every input, recognize $2^{\aleph_0}$ binary languages $\mathcal{U}_L^{\mathrm{bin}} \subseteq \{0, 1\}^*$ with two-sided error $< \varepsilon$ for every $\varepsilon \in (0, 1/2)$ (undecidable whenever $L$ is undecidable). Since a 1-head `2pfa` is a restricted special case of `2pfa`s augmented with $o(\log n)$ space, a counter, pebbles, or multiple heads, none of those resources changes the affirmative answer.

---

## Primary Source & Exact-Statement Check (`CHARTER.md` L15 / L48)

- **Verified verbatim against `tools/.arxiv_cache/eprint/1411.7647.src` (`2QCFAs_with_arbitrary_amplitudes_-_say_yakaryilmaz_-_TR.tex`, L192, L196–201, L810–818):**
  - L816 asks verbatim: *"Wang [Wan92] showed that the class of all languages recognized by 2pfa's using rational transition probabilities is strictly contained in the class of all deterministic context-sensitive languages. Can 2pfa's with uncomputable transitions recognize any undecidable language with bounded-error? Does the answer change if we allow the machine to use sublogarithmic space (or a counter, or pebbles, or multiple heads, etc.)?"*
  - Confirmed the unrestricted-time `2pfa` setting (contrasted in L192/L196/L199 with polynomial-expected-time `2pfa`s which recognize only regular languages by Dwork–Stockmeyer [DS90]).
- **Verified verbatim against `tools/.arxiv_cache/eprint/1608.00417.src` (`uncountable-probabilistic.tex`, L546–549):**
  - Explicitly leaves binary `$O(1)$-space (or equivalently 2PFAs)` open while solving `$\omega(1)$-space 2PCAs`; honestly credited in `TARGET.md` and `PROOF.md`.
- **Scope (`CHARTER.md` L15):** Exact, full resolution of both sentences of L816; unary-alphabet variant and non-polynomial expected running time are transparently disclosed in §5.

---

## Line-by-Line Mathematical Audit

1. **§1 Model & Remarks (L14–23):**
   - Exact standard 1-head `2pfa` model with endmarkers $\vdash, \dashv$.
   - Stationary-move elimination via 2-step bounce `(+1, -1)` (or `(-1, +1)` at $\dashv$) preserves exact halting probabilities and finite expected time even on empty input.
   - von Neumann fair-coin extractor using only `{r_L, 1 - r_L}`: $f(x) = 2x(1-x)$ is concave on $[1/4, 2^{-1/2}]$ with $\min = f(1/4) = 3/8$ ($f(2^{-1/2}) = \sqrt{2} - 1 > 3/8$ since $(11/8)^2 = 121/64 < 2$), producing exact fair flips with finite expected overhead $\le 8/3$ attempts independent of the simulated coin outcome.
   - 2-bit block encoding $\phi : \{0, 1, \#, \$\} \to \{0, 1\}^2$ preserves codeword alignment and exact transition probabilities.
2. **§2 Lemma 1 (Base-4 Encoding, L27–50):**
   - $\beta_L \in [1/3, 2/3]$, $1 - 1/\beta_L \in [-2, -1/2]$, $r_L = 2^{1 - 1/\beta_L} \in [1/4, 2^{-1/2}] \subset (0, 1)$.
   - $4^n \beta_L = m_n + \theta_n$ with $\theta_n \in [1/3, 2/3] \implies |\beta_L - k/4^n| \ge 1/(3 \cdot 4^n)$ for all $k \in \mathbb{Z}$, $4^n \beta_L \notin \mathbb{Z}$, $\lfloor 4^n \beta_L \rfloor = m_n \in [1, 4^n - 1]$, and $m_n \equiv d_n \pmod 4$.
   - Exact recovery $n \in L \iff (\max\{k : \phi(w(n, k)) \in \mathcal{U}_L^{\mathrm{bin}}\} \bmod 4) = 2$ proves injectivity ($2^{\aleph_0}$ languages), $L \le_T \mathcal{U}_L^{\mathrm{bin}}$ (undecidability), and uncomputability of $r_L$.
3. **§3.1–3.3 Pass 0 & Lemmas 2–3 (Phase 1, L61–116):**
   - Pass 0 deterministically checks $R = 0 (\# 0^+)^+ \$ (0^* 1^* \setminus \{\varepsilon\})$, ensuring $t_0 = 1$, $n \ge 1$, all blocks nonempty, and exactly $n + 1$ separators in $\{\#, \$\}$.
   - `Race(α, γ)` has unambiguous delimiter return (no `#`/`$` inside blocks) and exact $q = 1/(1 + 2^{\alpha x - \gamma y})$. Two-call success probability $q(1 - q) = r/(1+r)^2$ ($r = 2^{|\alpha x - \gamma y|} \ge 1$) is maximized globally at $r = 1$ ($1/4$) and strictly decreasing on $[1, \infty)$, bounding any mismatched separator ($|\alpha x - \gamma y| \ge C$) by $< 2^{-C} = (4/2^C) \cdot (1/4)$ while every other separator is $\le 1/4$.
   - Phase 1 i.i.d. rounds cancel $4^{-(n+1)}$ identically between `TEST` and `REF`, yielding $P_{\mathrm{enter}} = 1/(1 + 2^{-b}) \ge 1 - \varepsilon/2$ on $\mathcal{W}_{\mathrm{good}}$ and $P_{\mathrm{enter}} < 1/(1 + 2^b) < \varepsilon/2$ on any violation of $\mathcal{W}_{\mathrm{good}}$, terminating a.s. in finite expected time on every $w \in R$.
4. **§3.4 Lemma 4 (Phase 2, L118–147):**
   - Boundary cases $k = 0$ ($p_0 = 1/2 = \frac{1}{2} r_L^0$) and $k = M$ ($p_1 = 1/2 = \frac{1}{2} 2^0$) are exact; $p_0, p_1 > 0$ and batch halting probability $p^B + (1-p)^B \ge 2^{1-B} > 0$ guarantee a.s. halting in finite expected time on every $w \in R$ (including bad $M \neq 4^n$).
   - Exact exponent cancellation at $M = 4^n$: $p_0 / p_1 = 2^{4M - 4k/\beta_L} = 2^{\frac{4M}{\beta_L}(\beta_L - k/M)}$, with $|\frac{4M}{\beta_L}(\beta_L - k/M)| \ge \frac{4M}{2/3} \cdot \frac{1}{3M} = 2$, yielding $p_0/p_1 \ge 4$ ($k/M < \beta_L$) or $p_1/p_0 \ge 4$ ($k/M > \beta_L$) and batch acceptance probability $\ge 1/(1 + 4^{-B}) \ge 1 - \varepsilon/2$ vs. $\le 1/(1 + 4^B) < \varepsilon/2$.
5. **§4 Theorem 1 (L151–166):**
   - Phase 1 always hands off to Phase 2 in a single deterministic configuration ($\dashv$), so the two phases are independent. All 4 cases partition $\{0, 1\}^*$ (since $4^n \beta_L \notin \mathbb{Z}$), giving $\Pr[\text{accept}] \ge (1 - \varepsilon/2)^2 > 1 - \varepsilon$ on members and $< \varepsilon$ on all non-members (concrete $(4, 10, 10)$ gives $\ge \frac{16}{17} \cdot \frac{4^{10}}{4^{10}+1} > 15/16$ vs. $< 1/17 < 1/16$).

### Minor Non-Blocking Notes (Recommended Polish Before Report Sign-Off)
1. **`PROOF.md` L173 (Scope Note 2):** States expected running time on inputs of length $N = \Theta(4^n)$ is *"doubly exponential in $N$"* (citing `p_rej` $= \Theta(4^{-n}) = \Theta(1/N)$ and `Race` expected time $2^{\Theta(N)}$). Their product $\Theta(N) \cdot 2^{\Theta(N)} = 2^{\Theta(N)}$ is **singly exponential in $N$** (and **doubly exponential in $n$**). Recommend correcting L173 to *"singly exponential in $N$ (doubly exponential in $n$)"* before report sign-off (Theorem 1 itself claims only finite expected time, so this does not affect proof validity).
2. **`PROOF.md` L56–57:** L56's generic union-bound condition $2^{-b} \le \varepsilon/2$ gives $(b, C, B) = (5, 12, 3)$ at $\varepsilon = 1/16$, whereas L57 takes $(b, C, B) = (4, 10, 10)$, which achieves total error strictly below $1/16$ via the sharper exact product on L164 ($\frac{16}{17} \cdot \frac{4^{10}}{4^{10}+1} > 15/16$). Recommend adding one parenthetical phrase on L57 clarifying this (e.g., *"using the direct product bound of Theorem 1"*).
*(Also concurs with `check-3`'s 3 tiny stylistic observations on L23, L76, L157.)*

---

## Independent Verification Summary

1. **Author script (`verify.py`):**
   - `.venv/bin/python -B -W error -u targets/say-yakaryilmaz-1411.7647-2pfa-uncomputable/verify.py` → exit `0`, `ALL SUITES PASSED` (Suites 1–4 + internal AST audit 0 violations).
   - Audited `r_pow_rat_bounds` and `r_L_bounds`: exact integer bisection enclosure at scale $2^{60}$, sound for both $p > 0$ and $p < 0$ (no division by zero, monotonicity preserved).
   - External AST check (`audit_sy1411.py` Test 2): `bad=[]`, stdlib imports `{ast, inspect, math, sys}` with `math` used strictly for exact integer `{gcd, isqrt}`.
2. **Blind independent end-to-end verification (`scratch/audit_sy1411.py`, zero-float `Fraction`):**
   - Constructed a **single literal 1-head binary `2pfa`** combining Pass 0 + Phase 1 + Phase 2 end-to-end over tape alphabet $\{0, 1\}$, with **moves strictly in $\{-1, +1\}$** (zero stationary transitions) and **transition probabilities strictly in $\{0, r, 1-r, 1\}$** (literal embedded von Neumann fair-coin extractor), and solved the exact configuration Markov chain $(I - P)v = b$ over $\mathbb{Q}$ for `Pr[accept]`, `Pr[halt]`, and finite expected halting time `E[time]`.
   - Passed **14/14** test inputs (6 Pass-0 invalid binary formats, all 5 values $k \in \{0, 1, 2, 3, 4\}$ on good `0#0000$0^k 1^{4-k}`, and 3 invalid-length `R` strings), verifying `Pr[halt] == 1`, finite `E[time] > 0`, and bit-for-bit exact rational equality to the closed-form formula of Lemmas 2–4.

---

## Disposition

**`PASS`** (Round 1). Ready for Gate 3 final novelty audit (by an idle watcher distinct from Gate 2 `watch-4`); recommend applying the 2 tiny non-blocking remark edits (L173 & L57) before final report sign-off.
