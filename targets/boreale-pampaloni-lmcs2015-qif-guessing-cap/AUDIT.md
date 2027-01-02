# Independent Blind Audit: Boreale–Pampaloni Guessing-Entropy Capacity Disproof

- **Target:** [TARGET.md](TARGET.md)
- **Solution:** [COUNTEREXAMPLE.md](COUNTEREXAMPLE.md)
- **Verifier:** [verify.py](verify.py)
- **Verdict:** **`PASS`** (`blockers=0`, `nits=4`)

## Executive Summary

The disproof of Boreale and Pampaloni's guessing-entropy adaptive secrecy capacity conjecture ($C(\mathcal{S}) = \frac{K-1}{2}$, *LMCS* **11**(4:5), Section 5, VoR PDF p. 16) in [COUNTEREXAMPLE.md](COUNTEREXAMPLE.md) is **completely rigorous and gap-free (`0` mathematical blockers)**: for every $K \ge 2$, the finite deterministic $1$-action family $\mathcal{S}_{K, m}$ achieves $C(\mathcal{S}_{K, m}) \ge \frac{(K-1)m}{2} \to +\infty$ (and $> \frac{(K-1)m}{3} > \frac{K-1}{2}$ on strictly positive, tie-free rational priors $p_\varepsilon$), with concrete minimal ($n=3, K=2$), balanced ($n=4, K=2$), and source-database (`Example 3.1`, $n=10, K=8$, $I = 4.3 > 3.5$) witnesses. All primary-source definitions, theorem/section/page numbers, author names/order, DOI, verbatim conjecture, and *LMCS* `CC BY-ND 2.0` license footer (VoR PDF p. 31) match the compiled published VoR PDF (`31` pp., `0` primary-source blockers), no published prior-art disproof was found, and [verify.py](verify.py) passes every exact-arithmetic, AST-purity, determinism, and semantic-substance requirement (`sha8=210e92ab`, `414` lines, `3639` AST nodes, `RC=[0,0]`, `DET=True`, `0` `__pycache__`, all `6` `//` operators across `2` lines `L104` and `L120` verified exact zero-remainder integer divisions). Four minor cosmetic nits (`N1–N4`) are recorded below; none blocks `PASS`.

---

## 1. Primary-Source Alignment (Compiled *LMCS* VoR PDF, 31 pp.)

Verified directly against the compiled published *LMCS* Version of Record PDF (`arXiv:1507.05766v2`, `31` pp., `425,147` B, SHA-256 `11da20731ef2f7cbe5576687db9e5450408dd91aeb00c161d8ade16107a36dd4`) and its cached arXiv eprint source (`23a231f091f109eb92479fc5c3ff644ea82dc205b4f8953e9e797691a1b95151`; `arXiv:1507.05766` has `[v1]` and `[v2]`):

- **Bibliographic metadata & license (PASS):**
  - Title (*Quantitative Information Flow under Generic Leakage Functions and Adaptive Adversaries*), author spelling/order (Michele Boreale and Francesca Pampaloni), venue (*Logical Methods in Computer Science*, Vol. **11**(4:5), pp. 1–31, 2015; Submitted Dec. 9, 2014; Published Nov. 10, 2015), DOI (`10.2168/LMCS-11(4:5)2015`), `lmcs:1606`, PDF size, and SHA-256 digests match VoR PDF p. 1 verbatim.
  - VoR PDF p. 1 prints `CC Creative Commons`, and VoR PDF p. 31 footer prints **`Creative Commons Attribution-NoDerivs License`** (`http://creativecommons.org/licenses/by-nd/2.0/`, **CC BY-ND 2.0**), matching [TARGET.md](TARGET.md) L13.
- **Exact definitions, numbering, and verbatim conjecture (PASS):**
  - Verified Definition 2.1 (p. 3: finite nonempty mechanism $\mathcal{S}$, deterministic = $\{0,1\}$-valued $M_a$, zero restriction to singleton indistinguishability classes), Definition 2.2 (p. 4: concave, continuous uncertainty $U : \mathcal{P} \to \mathbb{R}$), Example 2.3 (p. 4: verbatim printed `n-1` slip in $G(p) \triangleq \sum_{i=1}^{n-1} i\cdot p(x_i)$), Eq. (2.2) & Definitions 2.8–2.9 (pp. 6–7: additive leakage $I_\sigma = U(X) - U_\sigma(X\mid Y)$, $I_\star$, and $C(\mathcal{S})$), Example 3.1 (Fig. 2 p. 8 & Fig. 6 p. 16: $n = 10$, $K = 8$ classes $\{1,2\}, \{4,5\}, \{3\}, \{6\}, \{7\}, \{8\}, \{9\}, \{10\}$), Definition 5.1 & Lemma 5.2 (p. 14), Proposition 5.4 (p. 15), Theorems 5.5–5.6 (pp. 16–17), and Example 5.7 (p. 17: omits $U = G$).
  - Verbatim conjecture on **Section 5, VoR PDF p. 16**: *"Concerning capacity, we do not have a general formula for the maximizing distribution. In what follows, we limit our discussion to two important cases for $U(\cdot)$, Shannon entropy and error entropy. In both cases, capacity only depends on the number $K$ of indistinguishability classes. For guessing entropy, we conjecture that $C(\mathcal{S}) = \frac{K-1}{2}$, but at the moment a proof of this fact escapes us."* — **100% verbatim match** in both [TARGET.md](TARGET.md) L34 and [COUNTEREXAMPLE.md](COUNTEREXAMPLE.md) L37.
  - Verified the historical diagnosis remarks in [COUNTEREXAMPLE.md](COUNTEREXAMPLE.md) §3 directly against the commented-out passages in the arXiv eprint tarball (Example 2.3 `n-1` query comment, conjecture check comment before Theorem 5.6, and the commented-out attempted proof equating unconstrained partial derivatives to $0$ using support-size truncation $|\mathrm{supp}(q)| - 1$).
  - Web search across 2015–2026 QIF literature surfaced no prior published disproof of this conjecture.

---

## 2. Line-by-Line Mathematical Audit of `COUNTEREXAMPLE.md`

Audited every construction, summation, inequality, and edge case from first principles: **0 mathematical defects**.

- **Deterministic $1$-action lower bound Eq. (1) (`COUNTEREXAMPLE.md` L41–L45, PASS):**
  - For deterministic $\mathcal{S}$ with $\mathrm{Act} = \{a\}$ and surjection $f : \mathcal{X} \to \mathcal{Y}$ ($|\mathcal{Y}| = K$), Lemma 5.2 gives $\mathcal{X}/{\equiv} = \{f^{-1}(y) : y \in \mathcal{Y}\}$ of size $K$. For strategy $\sigma = [a]$, $p_{[a]}(y) = p(c_y)$ and $p_{[a]}(\cdot \mid y) = p(\cdot \mid c_y)$ whenever $p(c_y) > 0$. By Definitions 2.8–2.9 alone (requiring no concavity assumption on $U$), $C(\mathcal{S}) \ge I_\star(\mathcal{S}, p) \ge I_{[a]}(\mathcal{S}, p) = I(X; [X])$. (For standard concave $G_{\mathrm{std}}$, Proposition 5.4 / Theorem 5.5 further give $I_\star(\mathcal{S}, p) = I(X; [X])$.)
- **Section 2.2 ($n = 3, K = 2$, PASS):**
  - Tie-free $p = (\frac{4}{9}, \frac{3}{9}, \frac{2}{9})$ on $c_1 = \{1\}, c_2 = \{2, 3\}$: $I_{\mathrm{std}} = \frac{16}{9} - \frac{11}{9} = \frac{5}{9} > \frac{1}{2}$, and (with support-size $G_{\mathrm{lit}}$) $I_{\mathrm{lit}} = \frac{10}{9} - \frac{3}{9} = \frac{7}{9} > \frac{1}{2}$.
  - Uniform $u = (\frac{1}{3}, \frac{1}{3}, \frac{1}{3})$ on $c_1 = \{1, 2\}, c_2 = \{3\}$: $I_{\mathrm{std}} = 2 - \frac{4}{3} = \frac{2}{3} > \frac{1}{2}$, $I_{\mathrm{lit}} = 1 - \frac{1}{3} = \frac{2}{3} > \frac{1}{2}$.
- **Section 2.3 ($\mathcal{S}_{2,2}$, $n = 4, K = 2$, PASS):**
  - Tie-free $p = (\frac{4}{10}, \frac{3}{10}, \frac{2}{10}, \frac{1}{10})$ on $c_1 = \{1, 3\}, c_2 = \{2, 4\}$: $I_{\mathrm{std}} = 2 - \frac{13}{10} = \frac{7}{10} > \frac{1}{2}$, $I_{\mathrm{lit}} = \frac{8}{5} - \frac{7}{10} = \frac{9}{10} > \frac{1}{2}$; multiplicative ratios $\frac{20}{13} > \frac{1}{2}$ and $\frac{16}{7} > \frac{1}{2}$.
- **Section 2.4 ($\mathcal{S}_{K, m}$ unbounded family for all $K \ge 2$, PASS):**
  - **Uniform prior:** $I_{\mathrm{std}} = \frac{Km+1}{2} - \frac{m+1}{2} = \frac{(K-1)m}{2}$ and $I_{\mathrm{lit}} = \frac{Km-1}{2} - \frac{m-1}{2} = \frac{(K-1)m}{2}$, exceeding $\frac{K-1}{2}$ for all $m \ge 2$ and diverging to $+\infty$ as $m \to \infty$.
  - **Tie-free prior $p_\varepsilon(x) = \frac{1}{n} + \varepsilon(n + 1 - 2x)$ ($n = Km$, $K \ge 2, m \ge 2$, $0 < \varepsilon < \frac{1}{K^2 m^2}$):**
    - Verified normalization $\sum_{x=1}^n p_\varepsilon(x) = 1$, strict decrease $p_\varepsilon(x) - p_\varepsilon(x+1) = 2\varepsilon > 0$ (unique global and within-class orderings), and full support $p_\varepsilon(n) > \frac{1}{n^2} > 0$.
    - Verified $\sum_{i=1}^t i(t + 1 - 2i) = -\frac{t(t^2 - 1)}{6}$, $\sum_{r=1}^K (Km + 1 - 2(r + K(j-1))) = K^2(m + 1 - 2j)$, exact closed forms for $G_{\mathrm{std}}(X)$ and $G_{\mathrm{std}}(X \mid [X])$, and exact Eq. (2): $I_{\mathrm{std}} = \frac{(K-1)m}{2} - \varepsilon \frac{Km(K-1)(Km^2 + 1)}{6}$.
    - At $\varepsilon = \frac{1}{2K^2 m^2}$: $I_{\mathrm{std}} = \frac{(K-1)m}{2} - \frac{(K-1)m}{12} - \frac{K-1}{12Km} > \frac{(K-1)m}{3} \ge \frac{2(K-1)}{3} > \frac{K-1}{2}$ (verified concretely at $(2, 2) \mapsto \frac{13}{16}$ and $(2, 10) \mapsto \frac{333}{80}$).
    - Verified $I_{\mathrm{lit}} - I_{\mathrm{std}} = m \sum_{r=1}^K (p_\varepsilon(r + K(m-1)) - p_\varepsilon(Km)) > 0$, so both $C_{\mathrm{std}}(\mathcal{S}_{K, m})$ and $C_{\mathrm{lit}}(\mathcal{S}_{K, m})$ diverge to $+\infty$ as $m \to \infty$.
- **Section 2.5 & Section 3 (Eq. (3) and Remarks 1–4, PASS):**
  - General partition uniform identity $I(X; [X]) = \frac{n^2 - \sum_{j=1}^K m_j^2}{2n}$ is exact under both $G_{\mathrm{std}}$ and support-size $G_{\mathrm{lit}}$; recovers $\frac{K-1}{2}$ at $m_j \equiv 1$ and yields $I = \frac{86}{20} = 4.3 > 3.5 = \frac{8-1}{2}$ on the paper's own `Example 3.1`.
  - $G_{\mathrm{lit}}$ non-concavity at $n = 2$ ($1 > \frac{1}{2}$) and multiplicative bound $\frac{Km+1}{m+1} > \frac{K-1}{2}$ for all $K \ge 2, m \ge 1$ are both exact.

---

## 3. Verifier Audit (`verify.py`) and Inspection of All `//` Operators

Executed `.venv/bin/python -u -B -W error targets/boreale-pampaloni-lmcs2015-qif-guessing-cap/verify.py` with `PYTHONHASHSEED=1` and `2`:

- **Integrity & exact metrics (PASS):**
  - SHA-256: `210e92ab711201ed5d6babed3a379669c061e6e76d089abfa17dc5ee0e71f772` (`sha8=210e92ab`), `414` lines, `3639` AST nodes — exact match to [TARGET.md](TARGET.md) L46 and [COUNTEREXAMPLE.md](COUNTEREXAMPLE.md) L5.
  - `RC=[0, 0]`, empty stderr under `-W error`, `DET=True` (byte-identical stdout on both seeds):
    ```text
    AST_SELF_AUDIT=PASS imports=['ast', 'signal', 'sys'] nodes=3639
    CHECK_A_MINIMAL_N3_K2=PASS istd=5/9 ilit=7/9 unif=2/3
    CHECK_B_S22=PASS istd=7/10 ilit=9/10 ratios=20/13,16/7
    CHECK_C_SKM_FAMILY=PASS pairs=30 eps_examples=13/16,333/80
    CHECK_D_GENERAL_PARTITION=PASS partitions=9
    CHECK_E_EXDBDET=PASS I=43/10>7/2
    CHECK_F_GLIT_NONCONCAVE_AND_MULT=PASS mult_pairs=180
    CHECK_G_NEG_CONTROLS=PASS controls=4
    ALL_CHECKS_PASSED
    ```
- **Pure-integer & AST-purity audit (PASS):**
  - Imports strictly `ast`, `signal`, `sys`; external AST scan confirms `0` `ImportFrom`, `0` `random`, `0` `float`/`complex` literals, `0` `ast.Div` (`/`), `0` `ast.Pow` (`**`), `0` `pow`/`eval`/`exec`/`input`/`compile`/`float`/`complex`/`__import__` calls, `0` `sys.argv` accesses, `signal.alarm(30)` active on L24, hardened `ast_self_audit()` (blocking `pow`, `ast.Div`, `ast.Pow`, `ImportFrom`, `sys.argv`, and restricting `open()` once to `__file__`), and `0` `__pycache__`/`.pyc` files.
- **Exhaustive audit of all `//` (`ast.FloorDiv`) operators (`6` operators across `2` lines — ALL exact zero-remainder divisions):**
  1. **`verify.py` L104 (`2` operators, inside `q(num, den=1)`):** `return (num // g, den // g)` where `g = igcd(num, den) > 0` (`den > 0`, `num != 0`). Since `g = gcd(|num|, den)`, `num % g == 0` and `den % g == 0` identically.
  2. **`verify.py` L120 (`4` operators, inside `q_mul(a, b)`):** `return ((a[0] // g1) * (b[0] // g2), (a[1] // g2) * (b[1] // g1))` where `g1 = igcd(a[0], b[1]) > 0` and `g2 = igcd(b[0], a[1]) > 0`. All four divisions have remainder `0` identically.
  - Zero silent floor-truncation bugs exist anywhere in [verify.py](verify.py).
- **Semantic substance (PASS):** Genuine exact-rational evaluators (`sort_desc_q`, `g_std`, `g_lit`, `leakage_det`) verify all 7 suites (`a`–`g`), including all explicit witnesses, 30 $(K, m)$ pairs, 9 partitions, Example 3.1, 180 multiplicative pairs, and 4 genuine negative controls with zero tautological stubs.

---

## 4. Formatting, Hygiene, and Non-Blocking Nits

- **[COUNTEREXAMPLE.md](COUNTEREXAMPLE.md) (140 lines, PASS):** Balanced math delimiters (`52` `$$`, `430` single-`$`); valid relative links `[TARGET.md](TARGET.md)` and `[verify.py](verify.py)`; zero filename refs to raw TeX/archive sources, zero absolute home paths, zero local-filesystem URI links, zero stray at-signs, zero internal workflow leaks.
- **[TARGET.md](TARGET.md) (46 lines, PASS):** Balanced math delimiters (`0` `$$`, `36` outside code / `40` raw single-`$`); valid relative links `[COUNTEREXAMPLE.md](COUNTEREXAMPLE.md)` and `[verify.py](verify.py)`; zero filename refs to raw TeX/archive sources, zero absolute home paths, zero local-filesystem URI links, zero stray at-signs, zero internal workflow leaks outside exempt YAML `status:`/`owner:`.
- **Non-blocking cosmetic nits (`4`):**
  - **N1 (`TARGET.md` L3 vs. L7, L22):** L3 cites `arXiv:1507.05766v2` while L7 (`identifiers`) and L22 cite `arXiv:1507.05766v1`; since the cached VoR PDF (`11da2073...`) is `arXiv:1507.05766v2`, harmonizing L7/L22 to `v2` is cleaner.
  - **N2 (`COUNTEREXAMPLE.md` L17, L65, L78, L111–L115, L132):** Evaluates the typo formula $G_{\mathrm{lit}}$ using support/class length $|q| - 1$ (explicitly stated on L17 and matching the authors' own commented-out derivation in the arXiv source). Under the alternative fixed-ambient-$n$ literal reading $G_{\mathrm{lit}}^{(n)}(q) = \sum_{i=1}^{n-1} i\,q_{(i)}$ (where conditionals on $|c| < n$ pad with trailing zeros so $G_{\mathrm{lit}}^{(n)}(p(\cdot \mid c)) = G_{\mathrm{std}}(p(\cdot \mid c))$), the small $n = 3, 4$ and Example 3.1 values fall below $\frac{K-1}{2}$, yet $\mathcal{S}_{K, m}$ still refutes the conjecture for every $K \ge 2$ via $I_{\mathrm{lit}}^{(Km)}(u) = \frac{(K-1)m}{2} - 1 > \frac{K-1}{2}$ for all $m \ge 4$ (diverging to $+\infty$). Standard concave guessing entropy $G_{\mathrm{std}}$ is completely immune to padding.
  - **N3 (`COUNTEREXAMPLE.md` L39, L130):** Quotes two short author-only LaTeX macro comments inside backticks in the historical diagnosis remarks (strictly commentary, zero raw source filenames, not used in the proof).
  - **N4 (`verify.py` L123–L125):** `q_div(a, b)` forwards `(b[1], b[0])` to `q_mul` without re-normalizing the sign when `b[0] < 0` (harmless here since every `q_div` call passes a strictly positive divisor).

**Final Verdict:** **`PASS`** (`blockers=0`, `nits=4`).
