# Blind Adversarial Audit (Pass 1): `karg-cjtcs1999.004-psamp-gen-reducible`

- **Auditor:** `audit-1` (`auto` / Gemini Pro Next, strictly blind — read ONLY `TARGET.md`, `PROOF.md`, `verify.py`, and the canonical VoR landing page and PDF directly; did NOT read `notes/` or prior gate receipts)
- **Target:** `targets/karg-cjtcs1999.004-psamp-gen-reducible/`
- **Verdict:** **`PASS`** (zero blocking defects; 2 minor non-blocking stylistic/expository observations noted below)

---

## 1. Primary Source & Canonical VoR Verification

Fetched the canonical *Chicago Journal of Theoretical Computer Science* (1999, Article 4) landing page and PDF directly and checked DOI resolution:
- **`vor_url` (`https://cjtcs.cs.uchicago.edu/articles/1999/4/contents.html`):** Live `HTTP 200` (published 22 April 1999, Published by MIT Press, Copyright 1999 Massachusetts Institute of Technology). `https://doi.org/10.4086/cjtcs.1999.004` returns `HTTP 302 -> http://cjtcs.cs.uchicago.edu/articles/1999/4/contents.html`.
- **`vor_pdf_url` (`https://cjtcs.cs.uchicago.edu/articles/1999/4/cj99-04.pdf`):** Live `HTTP 200`, `447,217` bytes, `31` PDF pages, SHA-256 `66e5761a758221ee51869dcab5ae6f7a8cc411d1bd937640ec3dbe18832ba06c` — exact match with `TARGET.md`.
- **Exact Open Problem (§5-7, article p. 26 = PDF p. 28, visually verified):**
  > *"On the other hand, it remains open whether Theorem 6 can be extended to p-samplable $\mu$."*
  Matches `TARGET.md` and `PROOF.md` verbatim.
- **Exact Definitions Verified Visually Against VoR PDF:**
  - §2-2 (p. 4): $\Sigma = \{0, 1\}$, $\langle x, y \rangle = d(x)01y$, $|\langle x, y \rangle| = 2|x| + |y| + 2$.
  - §2-3–§2-4 (pp. 4–5): $\mu_{\mathrm{st}}(x) = 1/(|x|(|x|+1)2^{|x|})$, $\mu \preceq \nu \iff \exists$ poly $p,\ \forall x,\ \mu(x) \le p(|x|)\nu(x)$, and $\mu \equiv \nu \iff \mu \preceq \nu \wedge \nu \preceq \mu$.
  - §2-5 (p. 5): $p$-samplable = PTM outputting $x$ on input $\lambda$ with probability $\mu(x)$ in time polynomial in $|x|$.
  - §2-6 (p. 5): NP search relation $R(x, w) \implies |w| = q_R(|x|)$, WLOG $\lambda$ is never a solution (witness).
  - §5-1 Definition 4, §5-2, Proposition 6 (pp. 19–20): all four conditions of generator reducibility, $f(y, rr') = f(y, r)$ and $g(y, \lambda, r) = \lambda$; Proposition 6 transfers Monte Carlo / Las Vegas generators allowing $f(y, r) = \bot$ (so $\phi$ may be a sub-probability measure with $\sum_x \phi(x) \le 1$, just as in the paper's own Proof of Theorem 6 on p. 25).
  - §5-5 (pp. 24–25): Bounded Halting $(K, \mu_K)$, $\mu_K(M, x, 1^k) = \frac{1}{|M|(|M|+1)2^{|M|} \cdot |x|(|x|+1)2^{|x|} \cdot k(k+1)}$, and $R_K(\langle M, x, 1^k \rangle, v)$ iff $v$ describes an accepting computation of $M$ on $x$ of length $\le k$.

---

## 2. Adversarial Line-by-Line Audit of `PROOF.md`

### 2.1. Lemma 1 (Normalized Coin-Stream Sampler, lines 31–48)
- Adding one initial dummy coin bit and consuming one coin bit per non-halting step guarantees $\tau = m + 1 \ge 1$ on every halting execution (including $m = 0$ immediate halting), so every $z \in Z_x$ lies in $\Sigma^+$ ($|z| \ge 1$). This eliminates any risk of $u = \lambda$ causing division by zero in $|u|(|u|+1)$ in $\mu_K$.
- Halting immediately on entering a halting state makes $Z = \bigcup_{x \in \Sigma^*} Z_x$ prefix-free, and determinism on coin tape $\omega$ makes $\{Z_x\}$ pairwise disjoint with $\sum_{z \in Z_x} 2^{-|z|} = \mu(x)$ (in particular, $\mu(x) = 0 \implies Z_x = \emptyset$, and non-terminating branches never enter $Z$).
- Output-rate bound $|x| \le c_0 |z|$ (Lemma 1(4)) and exact step relation $T_{S'} = T_S + 1$ (Lemma 1(3)) hold unconditionally. **Verified.**

### 2.2. Theorem 1 (Main Result, lines 52–123)
- **Step 1 ($M_R$ and $t_K$, lines 61–74):** $M_R(z)$ rejects $z = \lambda$, simulates $S'$ for exactly $\tau = |z| \ge 1$ steps (time $\mathrm{poly}(\tau)$, independent of $t_S$!), rejects unless $S'$ halts at step exactly $\tau$ outputting $x$ (hence $|x| \le c_0 \tau$), rejects if $q_R(|x|) = 0$ (matching §2-6: $\lambda$ is never a witness, while properly allowing $x = \lambda$ to be positive whenever $q_R(0) \ge 1$!), else guesses $w \in \{0, 1\}^{q_R(|x|)}$ onto a witness tape and verifies $R(x, w)$ in time $\mathrm{poly}(\tau)$. Thus a single monotone polynomial $t_K(\tau) \ge 1$ dominates both runtime and accepting-computation-history length on all $z \in \Sigma^+$, and $h(z) = \langle M_R, \langle z, 1^{t_K(|z|)} \rangle \rangle$ is injective on $\Sigma^+$. **Verified.**
- **Step 2 ($f, g \in \mathrm{FP}$, lines 76–88):** With $q \equiv 0$ (ignoring $r$, trivially satisfying $f(y, rr') = f(y, r)$), $f(y)$ inverts $y = \langle M, \langle z, u \rangle \rangle$ ($|z|, |u| < |y|$), checks $M = M_R$, $z \in \Sigma^+$, and $u = 1^{t_K(|z|)}$ in time $\mathrm{poly}(|y|)$ (computing integer $t_K(|z|)$ and checking $|u| = t_K(|z|)$ and $u \in 1^*$), simulates $S'(z)$ for $|z| \le |y|$ steps to obtain $x$ ($|x| \le c_0 |y|$), and enforces $|z| \le B(|x|)$. Checking $f, g \in \mathrm{FP}$ holds cleanly; $g(y, \lambda) = \lambda$ holds because $R_K(y, \lambda)$ is false. **Verified.**
- **Step 3 (Definition 4 Conditions 1–4, lines 90–123):**
  1. *Domain equivalence:* $f(y) = x \neq \bot \implies y = h(z)$ with $z \in Z_x$; deterministic steps 1–3 of $M_R(z)$ produce the identical $x$, so $y \in K \iff x \in D_R$.
  2. *Witness transformation:* Any $v$ with $R_K(h(z), v)$ encodes an accepting computation of $M_R(z)$ whose step-4 witness tape holds $w \in \{0, 1\}^{q_R(|x|)}$ satisfying $R(x, w)$.
  3. *Honesty:* Step 4 of $f$ enforces $|z| \le B(|x|)$, giving $|y| = 2|M_R| + 2|z| + t_K(|z|) + 4 \le p(|x|)$ for all $x \in \Sigma^*$ (including $x = \lambda$, since $\hat{t}_S(0) \ge 1 \implies B(0) \ge 1$).
  4. *Distribution equivalence ($\mu \equiv \varphi$):*
     - *Upper bound:* $C_R \ge 2$, $|z| \ge 1$, $t_K(|z|) \ge 1 \implies \varphi(x) \le \sum_{z \in Z_x, |z| \le B(|x|)} 2^{-|z|} \le \mu(x)$ for all $x \in \Sigma^*$ (including $\mu(x) = 0$ where both sides are $0$).
     - *Lower bound:* Monotonicity of $B$ and $t_K$ yields $C_R |z|(|z|+1) t_K(|z|)(t_K(|z|)+1) \le P(|x|)$ for all $1 \le |z| \le B(|x|)$, with $P(n) \ge 1$ for all $n \ge 0$ (no division by zero at $n = 0$). In worst-case mode ($B = \hat{t}_S$), every $z \in Z_x$ satisfies $|z| \le B(|x|)$, giving $\varphi(x) \ge \mu(x)/P(|x|)$. In conditional-expected-time mode ($B = 2\hat{t}_S$), $\mu(x) = 0$ is trivial ($0 \le 0$), and for $\mu(x) > 0$, Markov's inequality on $|Z| \ge 0$ given $S'(\lambda) = x$ retains at least half of $\mu(x)$, giving $\varphi(x) \ge \mu(x)/(2P(|x|))$.
  - **No hidden assumptions, no non-uniformity, no division by zero. Verified.**

### 2.3. Corollary 1 & Theorem 2 (Approximate Samplers $S(1^k)$, lines 129–171)
- **Corollary 1 (lines 129–133):** Direct application of Proposition 6 (VoR pp. 19–20) and transitivity of $\equiv$.
- **Theorem 2 (lines 135–171):**
  - Binary length-prefix encoding $u = \langle \mathrm{bin}(n+1), z \rangle$ satisfies $|\mathrm{bin}(n+1)| = \lfloor \log_2(n+1) \rfloor + 1 \le n + 1$, $2^{|\mathrm{bin}(n+1)|} \le 2(n+1)$, $|u| \ge 5$, and $2^{|u|} \le 16(n+1)^2 2^{|z|}$ (exact for all $n \ge 0$, $z \in \Sigma^+$).
  - Step 2 of $M_R^{(2)}$ and $f^{(2)}$ checks $n \le c_0 |z|$ *before* constructing $1^{k(n)}$ or evaluating $B(n)$, preventing exponential blowup from adversarial inputs with $n = 2^{\Omega(|u|)}$ while never rejecting any genuine execution outputting $|x| = n$ (by Lemma 1(4)).
  - Enforcing $|x| = n$ guarantees $u \mapsto z$ is injective for each fixed $x$.
  - With $\mu(x) \ge 2^{-p_0(|x|)}$: worst-case $k = p_0 + 1$ gives $\frac{1}{2}\mu(x) \le \tilde{\mu}_k(x) \le \frac{3}{2}\mu(x)$ and $\frac{\mu(x)}{2Q_2(|x|)} \le \varphi^{(2)}(x) \le \frac{3}{2}\mu(x)$; conditional-expected-time $k = p_0 + 2$ gives $\tilde{\mu}_k(x) \ge \frac{3}{4}\mu(x) > 0$ (well-defined conditioning!) and Markov retains $\ge \frac{3}{8}\mu(x)$, giving $\frac{3\mu(x)}{8Q_2(|x|)} \le \varphi^{(2)}(x) \le \frac{5}{4}\mu(x)$. **Verified.**

### 2.4. Minor Non-Blocking Observations
1. `PROOF.md` line 175 combines the `[BG95]` comparison and Scope/Non-Claims under heading `## 5. Relation to [BG95] and Scope and Non-Claims` rather than a standalone `## Scope and Non-Claims` heading (`TARGET.md` line 59 has the exact `## Scope and Non-Claims` heading, and both files explicitly contain `"not externally peer-reviewed and not formalized in Lean 4"`).
2. In Theorem 2 (line 136), the hypothesis *"for some polynomial $p_0$ (with positive integer coefficients)"* still allows $p_0(0) = 0$ if the constant term is $0$; this causes zero issue because $k(n) \ge p_0(n) + 1 \ge 1$ and $\mu(x) \ge 2^{-p_0(|x|)} > 0$ hold for all $n \ge 0$.

---

## 3. Verification Script, AST Audit, Hygiene, Siblings, and Clean-Room Tests

1. **`verify.py` execution:** `.venv/bin/python -B -W error -u targets/karg-cjtcs1999.004-psamp-gen-reducible/verify.py` exited `0` with verbatim output:
   `OK: all exact pure-integer checks passed`
   Zero `__pycache__` in `targets/karg-cjtcs1999.004-psamp-gen-reducible/`.
2. **Independent AST audit of `verify.py`:**
   - `AST_IMPORTS`: `[]` (zero imports).
   - `AST_BINOPS`: `['Add', 'Mult', 'Sub']` only (zero `Div`, `FloorDiv`, `Mod`, `Pow`, shifts, or bitwise ops).
   - `AST_AUGOPS`: `[]`.
   - `AST_UNOPS`: `['Not']`.
   - `AST_BAD`: `[]` (zero `float`/`complex` constants; zero `Decimal`, `Fraction`, `divmod`, `pow`, `round`, `eval`, `exec`, `compile`, `__import__`).
3. **`TARGET.md` & `PROOF.md` hygiene & sibling check:**
   - `tools.gen_index.parse_target_md(Path("targets/karg-cjtcs1999.004-psamp-gen-reducible/TARGET.md"))` parsed cleanly (`contested=False`, `status='candidate'`, `identifiers=['doi:10.4086/cjtcs.1999.004', 'zbl:0924.68090']`).
   - `TARGET.md`: `$$=0` (even), `$=144` (even), `## Scope and Non-Claims`: `True`, zero leaks (`file://`, `notes/`, `## Literature Check`, `OpenAlex`, `Semantic Scholar`, `HTTP 200`, `429` all `False`).
   - `PROOF.md`: `$$=48` (even), `$=1106` (even), Scope/Non-Claims with Lean/peer-review disclaimer present (lines 175–185), zero leaks.
   - Sibling grep across `targets/*/TARGET.md` returned only `targets/karg-cjtcs1999.004-psamp-gen-reducible/TARGET.md` (`0` siblings).
4. **Independent zero-shared-code clean-room stress tests (run in `/tmp/audit_karg/clean_room.py` using exact rational `Fraction` arithmetic, then deleted):**
   - Tested `x = ""` as a **positive** instance (`q_R(0) = 2`) under conditional-expected-time mode with **active over-budget truncation** (`32` depth-9 coin strings actively truncated at $B(0) = 6$, exact $E[|Z| \mid \text{out} = \lambda] = 25/9 \le 3$, exact $\frac{\mu(x)}{2P(|x|)} \le \varphi(x) \le \mu(x)$ verified for $x \in \{\lambda, 0, 1\}$ including $\mu(1) = 0$).
   - Tested end-to-end Theorem 2 approximate sampler on non-dyadic $\mu = (1/3, 1/3, 1/3)$ with $p_0 = 2$, $k = 3$, explicit $u = \langle \mathrm{bin}(n+1), z \rangle$, adversarial inflated-$n$ rejection ($n = 100 > c_0 |z| = 4$), and exact $\frac{\mu(x)}{2Q_2(|x|)} \le \varphi^{(2)}(x) \le \frac{3}{2}\mu(x)$.
   - Verbatim clean-room stdout:
     - `CLEAN_ROOM_EMPTY_POS_TRUNCATED=OK truncated=32 E_empty=25/9`
     - `CLEAN_ROOM_THEOREM2_NONDYADIC_APPROX=OK`
     - `ALL_CLEAN_ROOM_KARG_CHECKS_PASSED`

---

## 4. Final Verdict

**`PASS`** — Complete, self-contained, and rigorous resolution of Karg, Köbler, and Schuler (*CJTCS* 1999, Art. 4, §5-7, p. 26) with zero blocking defects, clean exact-integer verification, and verified clean-room stress tests. Ready for Gate 3.
