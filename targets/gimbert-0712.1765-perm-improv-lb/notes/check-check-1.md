# Gate 1 Independent Check — `gimbert-0712.1765-perm-improv-lb` (`check-1`)

**Verdict:** **PASS**

## 1. Files, Verbatim Primary Source & Local Dedup
- Present: [TARGET.md](file:///Users/kolin/Documents/open-math/targets/gimbert-0712.1765-perm-improv-lb/TARGET.md) (29 lines), [PROOF.md](file:///Users/kolin/Documents/open-math/targets/gimbert-0712.1765-perm-improv-lb/PROOF.md) (273 lines), [verify.py](file:///Users/kolin/Documents/open-math/targets/gimbert-0712.1765-perm-improv-lb/verify.py) (584 lines). `CONTESTED.md`: absent.
- Local dedup: zero hits in `INDEX.md`/`RESULTS.md` for `0712.1765` or `gimbert`.
- Verbatim source (fetched `https://lmcs.episciences.org/1119/pdf`, `HTTP 200`, 17 pp. to scratch):
  - Open question (p. 14, §4.2, and p. 16, Conclusion) matches verbatim.
  - SSG definition (§1.1, p. 3), normalization (§1.3, p. 4), Algorithm 2 (§4.2, p. 14), Lemma 3.7 / Proposition 3.9 (p. 12), and Lemma 4.4 (p. 15) all match `PROOF.md`.
  - Parameter disclosure ($2^{\Omega(\sqrt{|V_R|})} = 2^{\Omega(|G_n|^{1/3})}$ with $|V_R| = 2n^2 + 16n + 5$, $|V| = 2n^2 + 23n + 12$, bit-size $\Theta(n^3)$) is completely honest and verified exact.

## 2. Proof Audit & Clean-Room Verification (Zero-Float)
- **Lemma 1 (exact reduction $M \mapsto G(M)$):** Normalization ($\lambda \le \mathrm{val}(v) \le 1 - \varepsilon/2$), universal liveness ($\delta(r)(\odot) \ge \lambda > 0$), strategy correspondence ($\sigma_f(s) = (s, \arg\max f)$, $\tau_f(w_{\min}) = (s_0, a_0)$), affine value shift ($\mathrm{val}_{\sigma_f} = \frac{\lambda C}{1-\gamma} + \lambda V_\gamma^{\pi_f}$), and tie-breaking-independent step equivalence under strict unique $Q_\gamma$ maximizers are all airtight.
- **Lemma 2 (uniform discount perturbation bound):** Collapsed DAG depth $L = 7n + 3 < 28n \le M$, at most $n$ geometric self-loops $\mathbb{E}[G_k^2] \le 2M^2$, Cauchy–Schwarz, Bernoulli $1 - \gamma^t \le t\varepsilon$, $|r(u, a)| \le M$, and $|V_1^\pi(s)| \le M$ (verified across all phases A–D) yield $|V_\gamma^\pi - V_1^\pi| \le \frac{1}{16M}$, $|Q_\gamma^\pi - Q_1^\pi| \le \frac{1}{8M}$, and $\frac{1}{M}$-integer quantization gap $\ge \frac{3}{4M} > 0$. Airtight.
- **Phases A–D & Section 5:** Every closed-form $V_1$ formula, gap inequality, $R_2$ exact $\gamma < 1$ identity ($1 \le j \le i - 2$: bracket $\ge 5W_j - 4n - 4 > 0$, exact sign-for-sign match), and binary-counter sum $2(2^{n+1} - n - 2) + 5(2^n - 1) + 2n = 9 \cdot 2^n - 9$ (hence $\ge 9 \cdot 2^n - 8$ loop iterations) checked line-by-line and confirmed airtight.
- Independent zero-float clean-room verifier `scratch/check_gimbert07.py` written and run **before** reading `verify.py` (`.venv/bin/python -B -W error -u`, exit `0`, `CLEAN-ROOM CHECK PASSED`):
  - `MDP_TRACE` (`n = 1, 2, 3, 4`): exact counts (`|S|=11,18,25,32`, `|V_R|=23,45,71,101`, `steps=10,28,64,136`, `max|V1|=27,95,271,703=M-1`), perturbation bounds, integer $V_1$, exact `R2` identity, and strict unique $Q_\gamma$ maximizers at every step and terminal optimality.
  - `ALG2_SSG` (`n = 1, 2, 3` × 3 tie-breakers `asc`/`desc`/`rand`): `loops = 11, 29, 65` ($\ge 10, 28, 64 = 9 \cdot 2^n - 8$), identical policy traces across all 3 tie-breaking modes, affine value identity verified.

## 3. Audit of Finder's `verify.py`
- AST-pure (`lines=584`, `imports=[fractions.Fraction, ast]`, `floats=0`, `divs=0`).
- Ran cleanly with `.venv/bin/python -B -W error -u targets/gimbert-0712.1765-perm-improv-lb/verify.py` (exit `0`, `ALL_CHECKS_PASSED`: `Alg2 loops = 11, 29, 65 >= 10, 28, 64`, `asc==desc`, `R2_identities = 0, 0, 1, 4`, closed-form $V_1$ across all $2^n$ subsets for `n = 1..4`).

## 4. Non-Blocking Nits & Gate 2 Residuals
1. `PROOF.md:145` (Phase A, item 7): writes `for any l ∉ B and any j <= 2i with j < 2l` — should be `j <= 2l` (to include `l = i, j = 2i`, whose gap `+1` over `V_1(b_i)` is already proved in the inline parenthetical).
2. `PROOF.md:270` (§6 summary): says `confirming exact 9 * 2^n - 8 loop counts (10, 28, 64)` — actual `verify.py` output is `11 >= 10`, `29 >= 28`, `65 >= 64` (still strictly confirming the theorem's `>= 9 * 2^n - 8` bound; the extra `+1` iteration verifies self-consistency of the newly reached optimal strategy).
3. **Gate 2 / context note (`@watch-2`):** `G(M)` includes a single unreachable Min vertex `w_min` (with edges to `(s_0, a_0)` and `⊙`, valid under Gimbert–Horn §1.1 & §1.3; effectively a 1-player MDP instance, note `lmcs1119.pdf` p. 13 fn. 3 only remarks on the *naïve* algorithm terminating for 1-player games, not on polynomiality of Algorithm 2). Check `LMCS 5(2:9)` citers beyond `OCv2`'s `6` (esp. Fearnley *ICALP'10*/*JCSS'17*, Friedmann *IPCO'09*/*ICALP'11*, Horn's PhD thesis, Hansen–Miltersen–Zwick, Andersson–Miltersen, Ibsen-Jensen–Miltersen, Augers–Gimbert, Fearnley–Savani, Disser–Friedmann–Hopp, Ohlmann, and `S2`/`OA` when available) for any prior lower bound on Gimbert–Horn's Algorithm 2.
