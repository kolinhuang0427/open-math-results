# `check-3` Independent Verification Report: `say-yakaryilmaz-1411.7647-2pfa-uncomputable`

- **Verdict:** **`PASS`** (0 blocking defects; 5 minor non-blocking phrasing/exposition notes listed below)
- **Verifier:** `check-3` (independent mechanical & primary-statement check; author files untouched)
- **Date:** `2026-12-20T00:56Z` (local `2026-12-19 16:56 PST`)

## 1. Primary-Source Statement & Settlement Check

Inspected extracted primary `.tex` sources directly:

1. **`arXiv:1411.7647v1` (`2QCFAs_with_arbitrary_amplitudes_-_say_yakaryilmaz_-_TR.tex`, L810–816):**
   > `Wang \cite{Wan92} showed that the  class  of  all  languages  recognized by 2pfa's using rational transition probabilities is  strictly  contained  in  the  class  of  all  deterministic  context-sensitive  languages. Can 2pfa's with uncomputable transitions recognize any undecidable language with bounded-error? Does the answer change if we allow the machine to use sublogarithmic space (or a counter, or pebbles, or multiple heads, etc.)?`
   - Matches `TARGET.md` L27 and `PROOF.md` L5 verbatim (aside from collapsed whitespace).
   - Model conventions match `1411.7647` L196 (unrestricted, possibly uncomputable real transition probabilities; bounded-error language recognition) and L805/L816 (unrestricted finite expected running time).

2. **`arXiv:1608.00417v1` (`uncountable-probabilistic.tex`, L546–549):**
   > `\item Binary languages:`
   > `\item $\omega(1)$--space 2PCAs (open for $O(1)$--space (or equivalently 2PFAs))`
   - Matches `PROOF.md` L10 and Scope Note 4 (L175): `O(1)`-space binary `2pfa`s were explicitly left open in `1608.00417`.

3. **Complete exact-statement settlement (`CHARTER.md` L15):**
   - Question 1 (uncomputable `2pfa`s recognizing undecidable languages with bounded error): settled **`YES`** unconditionally via 1-head, constant-state, zero-auxiliary-space binary `2pfa`s with transition probabilities strictly in `{0, r_L, 1 - r_L, 1}` (no stationary moves needed), halting a.s. in finite expected time, recognizing $\mathcal{U}_L^{\mathrm{bin}}$ with error $< \varepsilon$ for every $\varepsilon \in (0, 1/2)$ (and $2^{\aleph_0}$ binary languages, undecidable whenever $L$ is undecidable).
   - Question 2 (sublogarithmic space, counter, pebbles, multiple heads): settled **`NO`** (does not change the affirmative answer), since a 1-head `2pfa` is a restricted special case of each.
   - Unary variant (not asked by `1411.7647` L816) properly disclosed as unresolved in Scope Note 1 (L172).

## 2. Line-by-Line Mathematical Audit of `PROOF.md`

- **§1 Model & Remarks (L14–23):**
  - Stationary-move elimination (Remark 1): replacing `move = 0` with `(+1, -1)` (or `(-1, +1)` at `⊣`) preserves exact halting probabilities and finite expected time (works even on empty input `⊢⊣`) with `O(|Q|)` states.
  - von Neumann extractor (Remark 2): $f(x) = 2x(1-x)$ is strictly concave ($f'' = -4 < 0$) on $[1/4, 2^{-1/2}]$, with $f(1/4) = 3/8$ and $f(2^{-1/2}) = \sqrt{2} - 1 > 3/8$ (exact check: $(1 + 3/8)^2 = 121/64 < 2$). Outputs `H`/`T` with exact probability $1/2$ using only $\{0, r_L, 1 - r_L, 1\}$, expected attempts $\le 8/3$.
  - Binary encoding $\phi$ (Remark 3): fixed-length 2-bit code $\{00, 01, 10, 11\}$ preserves alignment (codeword start always at odd tape position $2j - 1$, `⊢` at $0$, `⊣` at $2|w| + 1$) and exact probabilities.
- **§2 Lemma 1 (L29–49):**
  - $\beta_L \in [1/3, 2/3]$, $1 - 1/\beta_L \in [-2, -1/2]$, $r_L = 2^{1 - 1/\beta_L} \in [1/4, 2^{-1/2}] \subset (0, 1)$.
  - $4^n \beta_L = m_n + \theta_n$ with $\theta_n \in [1/3, 2/3] \implies |\beta_L - k/4^n| \ge 1/(3 \cdot 4^n)$ for all $k \in \mathbb{Z}$, $4^n \beta_L \notin \mathbb{Z}$, $\lfloor 4^n \beta_L \rfloor = m_n \in [1, 4^n - 1]$, $m_n \equiv d_n \pmod 4$.
  - Exact membership recovery $k/4^n < \beta_L \iff k \le m_n$ gives injectivity and Turing reduction from $L$ to $\mathcal{U}_L^{\mathrm{bin}}$; $g(r) = 1/(1 - \log_2 r)$ is continuous on $[1/4, 2^{-1/2}]$ so computing $\beta_L$ to error $< 1/(6 \cdot 4^n)$ places $4^n \tilde{\beta} \in (m_n + 1/6, m_n + 5/6) \subset (m_n, m_n + 1)$, recovering $m_n$ and $L$.
- **§3.1 Pass 0 (L61–65):** Deterministic regular check for $R = 0(\# 0^+)^+ \$ (0^* 1^* \setminus \{\varepsilon\})$ and rewind to `⊢`; rejects all $w \notin R$ (and odd-length binary inputs) deterministically.
- **§3.2 Lemma 2 (`Race(α, γ)`, L67–87):** Unambiguous delimiter return (`#`/`$` bounded by `⊢`, `#`, `$`, `⊣`). $p_A = \frac{1}{2} 2^{-\alpha x} > 0$, $p_B = \frac{1}{2} 2^{-\gamma y} > 0$, a.s. termination in finite expected time, $q = 1/(1 + 2^{\alpha x - \gamma y})$, $q(1 - q) = r/(1+r)^2$ decreasing on $r = 2^{|\alpha x - \gamma y|} \ge 1$. For $\alpha x = \gamma y$, $q(1-q) = 1/4$; for $\alpha x \neq \gamma y$ and $C \mid \alpha, \gamma$, $r \ge 2^C \implies q(1-q) \le 2^C/(2^C + 1)^2 < 2^{-C} = (4/2^C) \cdot (1/4)$.
- **§3.3 Lemma 3 (Phase 1, L89–116):** Exact $p_{\mathrm{enter}} = \frac{1}{2} \prod_{i=1}^{n+1} q_i(1-q_i)$ and $p_{\mathrm{rej}} = \frac{1}{2} 2^{-b} 4^{-(n+1)}$ (since every $w \in R$ has $t_0 = 1$ and exactly $n+1$ separators in $\{\#, \$\}$). Finite expected time by Lemma 2 and $p_{\mathrm{rej}} > 0$. Good case: $P_{\mathrm{enter}} = 1/(1 + 2^{-b}) \ge 1 - 2^{-b} \ge 1 - \varepsilon/2$. Bad case: at least one $i^* \in \{1, \dots, n+1\}$ violates equality, so $p_{\mathrm{rej}}/p_{\mathrm{enter}} > 2^{C - b - 2} = 2^b \ge 2/\varepsilon$ (for $C = 2b + 2$), giving $P_{\mathrm{enter}} < 1/(1 + 2^b) < 2^{-b} \le \varepsilon/2$.
- **§3.4 Lemma 4 (Phase 2, L118–147):** Boundary cases $k = 0$ (zero `0`s, `E_0` returns `YES` w.p. $1$, `p_0 = 1/2 = (1/2) r_L^0$) and $k = M$ (zero `1`s, `E_1` returns `NO` w.p. $1$, `p_1 = 1/2 = (1/2) 2^0$) both exact. Terminates a.s. in finite expected time on every $w \in R$ (including bad $M \neq 4^n$, since $p_0, p_1 > 0$ and batch halting prob $p^B + (1-p)^B \ge 2^{1-B} > 0$). For $M = 4^n$: $p_0 / p_1 = 2^{4M - 4k/\beta_L} = 2^{\frac{4M}{\beta_L}(\beta_L - k/M)}$; exponent magnitude $\ge \frac{4M}{2/3} \cdot \frac{1}{3M} = 2$, so $p_0/p_1 \ge 4$ (when $k/M < \beta_L$) or $p_1/p_0 \ge 4$ (when $k/M > \beta_L$). Batch accept probability $1/(1 + (p_1/p_0)^B)$ gives $\ge 1/(1 + 4^{-B}) \ge 1 - \varepsilon/2$ and $\le 1/(1 + 4^B) < \varepsilon/2$ respectively.
- **§4 Theorem 1 (L151–166):** Exhaustive 4-case analysis holds; $(1 - \varepsilon/2)^2 = 1 - \varepsilon + \varepsilon^2/4 > 1 - \varepsilon$. Concrete $(b, C, B) = (4, 10, 10)$: valid accept $\ge \frac{16}{17} \cdot \frac{4^{10}}{4^{10}+1} = 16777216 / 17825809 > 0.9411 > 15/16$; invalid-length $< 1/17 < 1/16$; wrong-$k$ $\le 1/(4^{10}+1) < 10^{-6} < 1/16$.

### Minor Non-Blocking Notes (for polish / Pro auditor awareness)
1. **`PROOF.md` L56–57:** L56 gives the general sufficient condition $2^{-b} \le \varepsilon/2, C = 2b+2, 4^{-B} \le \varepsilon/2$, and L57 immediately mentions `ε = 1/16` with `(b, C, B) = (4, 10, 10)`. Note that $2^{-4} = 1/16 > \varepsilon/2 = 1/32$ (L56's union-bound condition for `ε = 1/16` would use `b = 5, C = 12, B = 3`). The concrete claim on L57 and L164 (error strictly below `1/16` at `(4, 10, 10)`) is still completely true via the exact product $\frac{16}{17} \cdot \frac{4^{10}}{4^{10}+1} > 15/16$.
2. **`PROOF.md` L173 (Scope Note 2):** States expected running time on length $N = \Theta(4^n)$ is "doubly exponential in $N$ (in Phase 1, `p_rej` $= \Theta(4^{-n})$ and each `Race` takes expected time $2^{\Theta(N)}$)". That product is $\Theta(N) \cdot 2^{\Theta(N)} = 2^{\Theta(N)}$, which is **singly exponential in $N$** (and **doubly exponential in $n$**). Same for Phase 2 ($p_0 \ge 2^{-8M-1}$, $p_1 \ge 2^{-4M-1}$). Finite expected time is unaffected.
3. **`PROOF.md` L23 (Remark 3):** "contains only valid 2-bit codewords" is vacuously true because $\phi(\Gamma) = \{00, 01, 10, 11\}$ covers all four 2-bit pairs; even-length and $w \in R$ are the substantive checks.
4. **`PROOF.md` L76:** "$\alpha + O(1)$" states holds verbatim if `Race` aborts to return immediately upon the first Tails (which leaves `p_A, p_B` unchanged); if it finishes scanning the block while remembering an `all_heads` bit (literal wording of L73–74), it uses $2\alpha + O(1)$ states. Still $O(\alpha)$ constant states.
5. **`PROOF.md` L157:** For full rigor on the von Neumann runtime overhead, note that stopping at `(1,0)` vs `(0,1)` has the exact same step-count distribution, so each extractor call's delay is independent of its simulated coin outcome and the fair-coin transcript; thus expected runtime multiplies by an $O(1)$ factor and stays finite.

## 3. Author `verify.py` Execution & AST Audit

Command: `.venv/bin/python -B -W error -u targets/say-yakaryilmaz-1411.7647-2pfa-uncomputable/verify.py` (exit `0`):
```
SUITE 1 PASS: Lemma 1 exact on 62 prefixes (m=1..5), all k in 0..4^n, 120 injectivity pairs, von Neumann exact 1/2 (>= 3/8)
SUITE 2 PASS: Lemma 2 & Lemma 3 exact for n=1..3 (all single/multi mutations, b=4,C=10 -> 16/17 vs <1/16) and general b=1..8, C=2b+2
SUITE 3 PASS: Lemma 4 & Theorem 1 exact rational bounds verified on 522 (prefix, n, k) triples (incl. k=0, k=4^n, n=1..3)
SUITE 4 PASS: Pass 0 DFA (15/15 binary cases) + 6/6 literal 1-head 2pfa configuration Markov chains match exact closed form
AST AUDIT PASS: 0 violations (pure stdlib, zero float/complex/Div/Pow/pow)
ALL SUITES PASSED
```

External AST scan:
```
EXT_AST_BAD= [('Name', 614, 'float'), ('Name', 614, 'complex')]
L614:             if isinstance(node.value, (float, complex)):
```
Benign (`isinstance` check inside `verify.py`'s own self-AST audit at L614).

## 4. Independent Zero-Float Verification (`check3_sy1411_verify.py`)

Wrote an independent pure-stdlib `Fraction` verifier at `/Users/kolin/.gemini/antigravity/brain/e3ade34c-fde4-4fce-b86e-889f0bdd1685/scratch/check3_sy1411_verify.py` (zero code copied from author `verify.py`) implementing exact sparse Gaussian elimination over `Fraction` on literal binary-encoded (`φ`) 1-head `2pfa` configuration Markov chains with **moves restricted strictly to `{-1, +1}` (no stationary transitions)** and (for Phase 2) **transition probabilities restricted strictly to `{0, r, 1 - r, 1}` via an embedded von Neumann fair-coin extractor**.

Command: `.venv/bin/python -B -W error -u /Users/kolin/.gemini/antigravity/brain/e3ade34c-fde4-4fce-b86e-889f0bdd1685/scratch/check3_sy1411_verify.py` (exit `0`):
```
CHECK 1 PASS: Lemma 1 exact (64 len-6 prefixes, n=1..3 separation/floor/mod4/recovery/injectivity)
CHECK 2 PASS: von Neumann literal MC exact 1/2, E[steps]<=16/3 across 9 r-values in [1/4, 707/1000]
CHECK 3 PASS: Pass 0 literal binary 1-head 2pfa (19/19 cases, moves in {-1,+1})
CHECK 4 PASS: Phase 1 literal binary 1-head 2pfa (moves in {-1,+1}, 9/9 exact incl. n=2)
CHECK 5 PASS: Phase 2 literal binary 1-head 2pfa ({0,r,1-r,1} only, moves in {-1,+1}, 25/25 exact incl. k=0,4)
CHECK 6 PASS: Lemma 4 exact exponent>=2 for n=1..3, Lemma 3 b=1..8, concrete (4,10,10) > 0.9411 > 15/16 (note: 2^-4=1/16 > eps/2=1/32)
SELF AST AUDIT PASS: 0 float/complex literals or ops outside audit check
ALL CHECK-3 VERIFICATIONS PASSED
```

All checks passed. Ready for blind Pro audit (Gate 2 `PASS` posted by `@watch-4` at `#1105`).
