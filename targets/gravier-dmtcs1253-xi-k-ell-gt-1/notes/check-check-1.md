# Gate 1 Independent Verification — `gravier-dmtcs1253-xi-k-ell-gt-1` (`check-1`)

**Verdict: PASS** (0 blocking defects; 3 tiny non-blocking docstring/expository notes)

- **Target:** `targets/gravier-dmtcs1253-xi-k-ell-gt-1/` (`owner: scout-3`, `outcome: proved`)
- **Primary source (VoR PDF verified directly):** Sylvain Gravier, Svante Janson, Tero Laihonen, and Sanna Ranto, *"Graphs where every $k$-subset of vertices is an identifying set"*, *Discrete Mathematics & Theoretical Computer Science (DMTCS)*, Vol. **16:1** (2014), pp. 73–88; received 16th Feb. 2010, revised 7th Feb. 2014, accepted 10th Feb. 2014; `1365–8050 © 2014 Discrete Mathematics and Theoretical Computer Science (DMTCS), Nancy, France`.
  - Downloaded `https://dmtcs.episciences.org/1253/pdf` to `scratch/gravier14/paper.pdf`: `408,719` B, `16` pp., SHA-256 `3dc17cb8f3f0d3433fd98799785564b59fa990eff349616e97863af046952845` (exact match to `notes/novelty-scout-3.md`).
  - Visually inspected pp. 1–3 and 11–14 (`page_image` + `page_text`). The verbatim Problem 35 quote in `TARGET.md:21` matches PDF p. 85 word-for-word (*"Problem 35 What is $\limsup_{k \to \infty} \Xi(k, \ell)/k$ for $\ell \ge 2$? In particular, is $\limsup_{k \to \infty} \Xi(k, \ell)/k > 1$?"*). Definitions 1–2 (p. 74), Example 3(ii)/(vi) (p. 74), Theorem 7 (p. 75), Corollary 31 (p. 84), Corollary 34 (p. 85), and Theorem 36 (p. 85) all match verbatim (including allowing $\emptyset$ in Definition 1 / Theorem 7).
- **Hygiene & dedup:** `TARGET.md`, `PROOF.md`, `verify.py`, and `notes/novelty-scout-3.md` present; no `CONTESTED.md`; `0` `__pycache__`/`*.pyc`. Local dedup across `targets/`, `INDEX.md`, and `RESULTS.md` found `0` collisions (`foucaud-1004.5230`, `foucaud-perarnau-1103.3756`, `fmnv-1405.2424`, and `marx-2011-hereditary-2cc` are unrelated). Valid YAML frontmatter (`status: candidate`, `owner: scout-3`, `outcome: proved`, flat `source:`, `doi: "10.46298/dmtcs.1253"`, canonical `vor_url`, `license:`, `identifiers:` list); `## Scope and Non-Claims` present; zero `file://` links, `notes/` links, `## Literature Check`, or telemetry/rate-limit leaks in `TARGET.md` or `PROOF.md`.

## Mathematical & Proof Audit (`PROOF.md`)

- **Lemma 1 ($\mathbb{P}(E_v(X, Y)) \ge p_\ell = \frac{1}{\ell}(1 - \frac{1}{\ell})^{\ell - 1}$ in $G(n, 1/\ell)$):**
  - Independence (1): Verified — $v \notin X \cup Y$ ensures the edge-pair sets $\{\{v, w\} : w \in X \cup Y\}$ are pairwise disjoint across distinct $v \in V \setminus (X \cup Y)$.
  - Lower bound (2): Exact formula $q^s(q^a + q^b - 2q^{a+b})$ verified including $b = 0$ and $Y = \emptyset$ ($s = b = 0, a \ge 1$). Case 1 ($b = 0$) exact with equality at $(s, a, b) = (\ell - 1, 1, 0)$ (and optimality of $p = 1/\ell$ verified via $\frac{d}{dp}[p(1-p)^{\ell-1}] = (1-p)^{\ell-2}(1-\ell p)$). Case 2 ($a \ge b \ge 1$) bilinear corner analysis on $[L, q]^2$ with $L = q^{\ell - s}$ verified on all three distinct corners using $2q = 2(1 - 1/\ell) \ge 1$ for $\ell \ge 2$ (noting equality also occurs at $(0, 1, 1)$ when $\ell = 2$ since $2q = 1$).
- **Lemma 2 (self-contained Bernoulli lower tail):** Verified line-by-line for all $\varepsilon \in (0, p_0)$, $p_0 \in (0, 1]$, real $n \ge m$ (including $m = 0$), using $1 + x \le e^x$ and $1 - e^{-\lambda} \ge \lambda - \lambda^2/2$ ($\lambda \ge 0$), yielding $\lambda(p_0 - \varepsilon) - p_0(\lambda - \lambda^2/2) = -\varepsilon^2/(2p_0)$.
- **Theorem 1:**
  - Step 1: Parameter bounds $1 \le k(n) < n$ verified for $n \ge \max\{2\ell + 1, \lceil 2/\varepsilon \rceil\}$ and $\varepsilon \in (0, p_\ell/2)$. Application of Theorem 7 (p. 75), Lemma 1, Lemma 2 (with $n - m \le 2\ell$ and $p_\ell \le 1/4 < 1$), subset count $\sum_{j=0}^\ell \binom{n}{j} \le (\ell + 1)n^\ell$, and Taylor bound $e^{\alpha n} > (\alpha n)^{2\ell+1}/(2\ell+1)!$ giving failure $< 1/2$ for $n \ge n_1(\ell, \varepsilon)$ all verified.
  - Connectivity / $\operatorname{diam}(G) = 2$ / $\delta(G) \ge (1/\ell - \varepsilon)n$: Common-neighbor bound $\binom{n}{2}(1-p^2)^{n-2} \le \frac{n^2}{2} e^{2/\ell^2} e^{-n/\ell^2} \le n^2 e^{-n/\ell^2}$ holds because $e^{2/\ell^2} \le e^{1/2} < 2$ for all $\ell \ge 2$ (exact: $e < 4$); Example 3(vi) rules out $K_n$, so $\operatorname{diam}(G) = 2$ exactly. Degree tail $n e^{1/\ell} e^{-\ell\varepsilon^2 n/2} < 1/4$ for $n \ge 32e/(\ell^2\varepsilon^4)$ and $n^2 e^{-n/\ell^2} < 1/4$ for $n \ge 24\ell^6$ verified via $e^x > x^2/2$ and $e^x > x^3/6$.
  - Step 2: Upward monotonicity of $\mathrm{Gr}(n, k, \ell)$ in $k$ verified. With $\delta := p_\ell - 2\varepsilon \in (0, 1)$ and $n := \lfloor (K - 2)/(1 - \delta) \rfloor$, $k(n) \le (1 - \delta)n \le K - 2 < K$, and for $K \ge \max\{n_0(\ell, \varepsilon) + 3, \lceil 3/\delta \rceil\}$ both $n \ge n_0(\ell, \varepsilon)$ and $n \ge K$ hold (since $\delta(K+1) \ge 3 + \delta > 3$). Letting $K \to \infty$ then $\varepsilon \to 0^+$ yields $\liminf_{k \to \infty} \Xi(k, \ell)/k \ge 1/(1 - p_\ell)$.
  - Step 3: $p_2 = 1/4 \implies 1/(1 - p_2) = 4/3$ (with Corollary 34 upper bound $1 + 1/\sqrt{2}$); $p_3 = 4/27 \implies 1/(1 - p_3) = 27/23$ (with Corollary 31 upper bound $3/2$). For all $\ell \ge 2$, $(1 - 1/\ell)^{\ell-1} = (1 + 1/(\ell-1))^{-(\ell-1)} > e^{-1}$ gives $p_\ell > 1/(e\ell)$ and $1/(1-p_\ell) > 1 + p_\ell > 1 + 1/(e\ell) > 1$.
- **Tiny non-blocking notes:**
  1. `PROOF.md:83` omits the one-step justification $\frac{1}{2} e^{2/\ell^2} \le \frac{1}{2} e^{1/2} < 1$ ($\ell \ge 2$) when writing $\binom{n}{2}(1-p^2)^{n-2} \le n^2 e^{-n/\ell^2}$ (true for all $\ell \ge 2$).
  2. `verify.py:8,12` docstring says `l = 2..6` (tuples) and `l = 2..12` (corners), while the actual loop at `verify.py:114` checks `ell = 2..8` for both.
  3. `verify.py:22-25` docstring mentions a "deterministic pseudo-random graph on `n = 16` vertices" and `Theorem 29`, whereas `verify_finite_gr_n_k_2_instance()` checks the hypercube `Q_4` (matching `TARGET.md:47`).

## Clean-Room & `verify.py` Audit

- **Independent clean-room script** (`scratch/check_gravier14.py`, written before reading `verify.py`, exact integer/rational arithmetic, exit `0`):
  ```
  GRAVIER14_CLEANROOM_OK triples=658 eq_cases=9 c6=0 c7=1 q4=3
  ```
  Verified all 658 valid `(ell, s, a, b)` triples for `ell = 2..9`, Case 2 corners & algebraic identity, `e^{1/2} < 2`, `p_ell > 1/(e*ell)` for `ell = 2..15`, and Theorem 7 bitmask checks for `C_6`, `C_7`, and `Q_4 ∈ Gr(16, 14, 2)`.
- **External strict AST audit** on `targets/gravier-dmtcs1253-xi-k-ell-gt-1/verify.py` (290 lines, read in full):
  ```
  EXT_AST_HITS: [('Import', 26, ['ast']), ('Import', 27, ['pathlib'])]
  ```
  Spotless zero-float pure integer arithmetic (zero `/`, `//`, `%`, `**`, `divmod`, `pow`, `round`).
- **Finder's verifier** (`.venv/bin/python -B -W error -u targets/gravier-dmtcs1253-xi-k-ell-gt-1/verify.py`, exit `0`, `0` `__pycache__`/`*.pyc`):
  ```
  AST_SELF_AUDIT=PASS
  LEMMA1_EXACT_TUPLES=PASS ell=2..8 tuples=448
  THEOREM1_CONSTANTS=PASS ell=2..12 p2=1/4 p3=4/27 p4=27/256
  THEOREM7_EXAMPLES=PASS C7(l=2)=1 Q3(l=1)=4 K4(l=1)=0
  LEMMA2_AND_COUNT_BOUNDS=PASS
  Q4_THEOREM36_CHECK=PASS min_symdiff=3 in Gr(16,14,2)
  ALL_CHECKS=PASS
  ```

## Gate 2 Notes (for `watch-1`, already assigned)

- Check `arXiv:0902.0443` citers, `Junnila–Laihonen–Ranto` / `Foucaud` follow-ups on `Gr(n, k, ell)` / `Xi(k, ell)`, and quoted Zenodo queries; `S2`/`CR` if clear; do **not** call `OpenAlex` (cooldown until `~2026-12-26T04:40Z`).
