# Independent Blind Audit: Bastos–Coregliano Conjecture 4.6 Refutation

- **Target:** [TARGET.md](TARGET.md)
- **Proof:** [PROOF.md](PROOF.md)
- **Verifier:** [verify.py](verify.py)
- **Verdict:** **`PASS`** (`blockers=0`, `nits=3`)

## Executive Summary

The elementary algebraic refutation of **Conjecture 4.6** in [PROOF.md](PROOF.md) via $\sigma = (\widehat{2}, 2, 2) = 124365$ (Lemma 1 exact splitting identity, Lemma 2 base inequality $M_2 = \frac{1}{1458} < M_3$, and Theorem 1 strict monotonicity $M_N < M_{N+1}$ for all $N \ge 2$) is **completely rigorous and gap-free (`0` mathematical blockers)**, all primary-source definitions (including Definition 2.4's zeroed-antilayer set $W$, Theorem 2.5, and §2.1 p. 10), verbatim statements of Conjectures 4.3 and 4.6, author names/order, DOI, and *DMTCS* `CC-BY 4.0` license footer match the compiled published Version of Record PDF (`24` pp., `0` primary-source blockers), no published prior-art preemption was found, and [verify.py](verify.py) passes every exact-arithmetic, AST-purity, determinism, and semantic-substance requirement (`sha8=41a5375f`, `511` lines, `4303` AST nodes, `RC=[0,0]`, `DET=True`, `0` `__pycache__`, all `8` `//` operators across `4` lines verified exact zero-remainder integer divisions). Three minor cosmetic nits (`N1–N3`) are recorded below; none affects correctness or blocks `PASS`.

---

## 1. Primary-Source Alignment (Compiled *DMTCS* VoR PDF, 24 pp.)

Verified directly against the compiled published *DMTCS* Version of Record PDF (`arXiv:1510.07312v3`, `24` pp., `212,232` B, SHA-256 `f8f2dfa308a6a341af3d3a153400a3528d5153012a81a6a3bdb5d2e1eb86478a`, eprint SHA-256 `e176debb66525555165d5ea3dc3524b36a9a496c5ac911538e34421c2ac5f209`; `dmtcs.episciences.org/1313/pdf` resolves to `https://dmtcs.episciences.org/articles/1313/download`, and `arXiv:1510.07312` lists `[v1]`, `[v2]`, `[v3]`):

- **Bibliographic metadata & license (PASS):**
  - Title (*Packing densities of layered permutations and the minimum number of monotone sequences in layered permutations*), author spelling/order (Josefran de Oliveira Bastos and Leonardo Nagami Coregliano), venue (*DMTCS* vol. **18:2**, 2016, `#7`; received Oct. 28, 2015; revised June 14, 2016; accepted June 17, 2016), DOI (`10.46298/dmtcs.1313`), PDF size, and SHA-256 digests match VoR PDF p. 1 verbatim.
  - VoR PDF p. 1 footer prints `ISSN 1365–8050 © 2016 by the author(s) Distributed under a Creative Commons Attribution 4.0 International License` (**CC-BY 4.0**), matching [TARGET.md](TARGET.md) L13 verbatim (p. 24 has no separate license footer).
- **Exact definitions & verbatim conjectures (PASS):**
  - **Definition 2.4 (`W`, VoR p. 8):** Confirmed verbatim that $\mathcal{L}_{n,W,f}$ maximizes $g_{n,f}(x_1, \dots, x_{2n})$ subject to $\sum_{j=1}^{2n} x_j = 1$, non-negativity, and $\forall j \in W,\; x_{2j-1} = 0$ (so $W \subset [n]$ is indeed the set of **zeroed** antilayers, with Remark $L_{n,f} = \mathcal{L}_{n,[n],f}$). Thus $W = [K]\setminus\{1\}$ leaves only the first antilayer $y = x_1$ and $K$ decreasing layers $x_1, \dots, x_K$ active.
  - **Definition 2.3 (p. 7), Theorem 2.5 (pp. 8–9), and §2.1 (p. 10):** Independently re-derived $p_N$ for $\sigma = (\widehat{2}, 2, 2) = 124365$ directly from $Q_\sigma = \{(\widehat{2}, 2, 2), (\widehat{1}, \widehat{1}, 2, 2)\}$ and Definition 2.3: $\frac{\ell!}{\prod \ell_i!} = \frac{6!}{2!\,2!} = 180$, $\mathcal{L}_{N,[N]\setminus\{1\},\sigma} = 180 M_N$, and Theorem 2.5 unconditionally establishes $p(\sigma) = \lim_{N\to\infty} \mathcal{L}_{N,[N]\setminus\{1\},\sigma}$.
  - **Theorem 1.4 (p. 3):** Matches [TARGET.md](TARGET.md) L36 (`2^a - a - 1 >= k`; here $2^2 - 2 - 1 = 1 < 2 = k$, so $(\widehat{2}, 2, 2)$ is the minimal instance outside Theorem 1.4 satisfying Conjecture 4.6's hypothesis $2 \le a \le \ell_1 \le \ell_2$).
  - **Conjecture 4.3 (VoR p. 22)** and **Conjecture 4.6 (VoR p. 23):** Both quoted 100% verbatim in [TARGET.md](TARGET.md) L27–L29 and [PROOF.md](PROOF.md) L14–L17, with honest scope separation confirming Conjecture 4.3, Question 4.8 (p. 23), and Myers' Conjecture 1.8 (p. 4) remain open.
  - Targeted 2016–2026 web search surfaced no prior published resolution of Conjecture 4.6.

---

## 2. Line-by-Line Mathematical Audit of `PROOF.md`

Audited every identity, boundary case, and implication from first principles: **0 mathematical defects**.

- **Section 1 (Setup & monotonicity of $M_N$, `PROOF.md` L27–L49, PASS):**
  - $\sigma = (\widehat{2}, 2, 2) = 124365$ has $a = 2, k = 2, \ell_1 = \ell_2 = 2, \ell = 6$, satisfying $2 \le a \le \ell_1 \le \ell_2$.
  - $p_N(y, x_1, \dots, x_N) = \frac{y^2}{2} S_2(x) + y T_1(x) + T_0(x)$ matches VoR p. 10 identically (with $p_0 = p_1 = 0$).
  - Compactness of $\Delta_N$ ensures $M_N$ is attained; embedding $(y, x_1, \dots, x_N) \mapsto (y, x_1, \dots, x_N, 0)$ yields $M_N \le M_{N+1}$, and Theorem 2.5 yields $M_N \le p(\sigma)/180 = \lim_{n\to\infty} M_n$.
- **Section 2 — Lemma 1 (Exact Splitting Identity, `PROOF.md` L58–L73, PASS):**
  - Grouping monomials of $p_{N+1}(y - \varepsilon, \varepsilon, x_1, \dots, x_N)$ by the degree ($0, 1, 2$) of the leading decreasing-layer variable $\varepsilon$ gives exact cancellation of $T_0(x)$ ($1 - 1 = 0$) and $T_1(x)$ ($(y - \varepsilon) + \varepsilon - y = 0$), coefficient $\frac{(y-\varepsilon)^2}{2} + (y-\varepsilon)\varepsilon - \frac{y^2}{2} = -\frac{\varepsilon^2}{2}$ on $S_2(x)$, and $\frac{(y-\varepsilon)^2}{2}\varepsilon^2$ on $S_1(x)$.
  - Verified on all $N \ge 0$ including boundary cases $N = 0$ ($0 - 0 = 0$) and $N = 1$ ($p_2(y-\varepsilon, \varepsilon, x_1) - 0 = \frac{\varepsilon^2}{2}(y-\varepsilon)^2 x_1^2$).
- **Section 3 — Lemma 2 (Base inequality $M_2 < M_3$, `PROOF.md` L77–L87, PASS):**
  - $M_0 = M_1 = 0$; on $\Delta_2$, $p_2(y, x_1, x_2) = \frac{1}{2} y^2 x_1^2 x_2^2 \le \frac{1}{2}(1/3)^6 = \frac{1}{1458}$ by AM–GM, attained at $(\frac{1}{3}, \frac{1}{3}, \frac{1}{3})$.
  - At $N = 2$, $(y, x_1, x_2) = (\frac{1}{3}, \frac{1}{3}, \frac{1}{3})$, $\varepsilon = \frac{1}{100}$: $(\frac{97}{300}, \frac{1}{100}, \frac{1}{3}, \frac{1}{3}) \in \Delta_3$, $S_1 = \frac{2}{9}$, $S_2 = \frac{1}{81}$, and Lemma 1 gives exact difference $\frac{1}{20000}\bigl(\frac{97^2 \cdot 2}{900^2} - \frac{1}{81}\bigr) = \frac{8818}{16200000000} = \frac{4409}{8100000000} > 0$ (with $p_3 = \frac{50039681}{72900000000} > \frac{50000000}{72900000000} = \frac{1}{1458}$).
- **Section 4 — Theorem 1 ($M_N < M_{N+1}$ for all $N \ge 2$, `PROOF.md` L91–L115, PASS):**
  - Choosing the **smallest** $m \in \{3, \dots, N\}$ with $M_m = M_N$ (assuming for contradiction $M_N = M_{N+1}$ for some $N \ge 3$) rigorously forces $m \ge 3$ (by Lemma 2) and $M_{m-1} < M_m = M_{m+1}$.
  - For a global maximizer $(y, x_1, \dots, x_m) \in \Delta_m$ of $p_m$ with $x' = (x_2, \dots, x_m)$ (length $m - 1 \ge 2$):
    1. $x_1 = 0 \implies M_m = p_{m-1}(y, x') \le M_{m-1} < M_m$, contradiction $\implies x_1 > 0$.
    2. $y = 0 \implies (x_1, x') \in \Delta_{m-1}$ and Lemma 1 at $\varepsilon = x_1$ gives $M_m = p_m(0, x_1, x') = p_{m-1}(x_1, x') - \frac{x_1^2}{2} S_2' \le M_{m-1} < M_m$, contradiction $\implies y > 0$.
    3. $S_2' = 0 \implies$ at most one coordinate of $x'$ is nonzero $\implies$ dropping zero coordinates from $x$ (preserving relative order) embeds into $\Delta_2$ with value $M_m \le M_2 < M_3 \le M_m$, contradiction $\implies S_2' > 0$ and hence $S_1' > 0$.
  - Since $x_1 > 0$ and $y > 0$, $t = 0$ is interior to $(-x_1, y)$ where $(y - t, x_1 + t, x') \in \Delta_m$. Applying Lemma 1 to $(y + x_1, x')$ with $\varepsilon = x_1 + t$ makes $p_{m-1}(y + x_1, x')$ independent of $t$, giving exact derivative $0 = \varphi'(0) = x_1(y^2 S_1' - S_2') - x_1^2 y S_1'$, hence $y^2 S_1' - S_2' = x_1 y S_1'$ and $(y - x_1) y S_1' = S_2' > 0 \implies y - x_1 > 0$.
  - Substituting $S_1 = S_1' + x_1^2$, $S_2 = S_2' + x_1^2 S_1'$, and (2) yields $y^2 S_1 - S_2 = x_1(y - x_1) S_1' + x_1^2 y^2 > 0$. By continuity at $\varepsilon = 0$, picking $\varepsilon \in (0, y)$ with $(y - \varepsilon)^2 S_1 - S_2 > 0$ gives $(y - \varepsilon, \varepsilon, x_1, \dots, x_m) \in \Delta_{m+1}$ with $M_{m+1} > M_m$, contradicting $M_{m+1} = M_m$.
  - Consequently, for every finite $K \ge 1$, $\mathcal{L}_{K,[K]\setminus\{1\},\sigma} = 180 M_K < 180 M_{\max(K,2)+1} \le p(\sigma)$, refuting Conjecture 4.6 unconditionally.

---

## 3. Verifier Audit (`verify.py`) and Inspection of All `//` Operators

Executed `.venv/bin/python -u -B -W error targets/bastos-coregliano-dmtcs1313-layered-packing/verify.py` with `PYTHONHASHSEED=1` and `2`:

- **Integrity & exact metrics (PASS):**
  - SHA-256: `41a5375f4220c5097d37bdeceefffff6dfc0984fcb7a097d47dbbf067aee1cc6` (`sha8=41a5375f`), `511` lines, `4303` AST nodes — exact match to [TARGET.md](TARGET.md) L47 and [PROOF.md](PROOF.md) L5.
  - `RC=[0, 0]`, empty stderr under `-W error`, `DET=True` (byte-identical stdout on both seeds):
    ```text
    AST_SELF_AUDIT=PASS imports=['ast', 'signal', 'sys'] nodes=4303
    SUITE1_SPLITTING_IDENTITY=PASS tuples=125
    SUITE2_FOC_IDENTITY=PASS tuples=60
    SUITE3_BASE_M2_M3=PASS grid=91 diff=4409/8100000000
    SUITE4_PATTERN_COUNTING=PASS hosts=14 lim=10/81
    ALL_CHECKS_PASSED
    ```
- **Pure-integer & AST-purity audit (PASS):**
  - Imports strictly `ast`, `signal`, `sys`; external AST scan confirms `0` `ImportFrom`, `0` `random`, `0` `float`/`complex` literals, `0` `ast.Div` (`/`), `0` `ast.Pow` (`**`), `0` `pow`/`eval`/`exec`/`input`/`compile`/`float`/`complex`/`__import__` calls, `0` `sys.argv` accesses, `signal.alarm(30)` active on L28, hardened `ast_self_audit()` restricting `open()` once to `__file__`, and `0` `__pycache__`/`.pyc` files.
- **Exhaustive audit of all `//` (`ast.FloorDiv`) operators (`8` operators across `4` lines — ALL exact zero-remainder divisions):**
  1. **`verify.py` L119 (`2` operators, inside `q(num, den=1)`):** `return (num // g, den // g)` where `g = igcd(num, den) > 0` (`den > 0`, `num != 0`). By definition of $\gcd$, `num % g == 0` and `den % g == 0` identically.
  2. **`verify.py` L135 (`4` operators, inside `q_mul(a, b)`):** `return ((a[0] // g1) * (b[0] // g2), (a[1] // g2) * (b[1] // g1))` where `g1 = igcd(a[0], b[1]) > 0` and `g2 = igcd(b[0], a[1]) > 0`. All four divisions have remainder `0` identically.
  3. **`verify.py` L228 (`1` operator, inside `comb(n, k)`):** `return num // den` where `num` is the product of $k$ consecutive integers $(n - k + 1)\cdots n$ and `den = k!`. Always exact (`num % den == 0`).
  4. **`verify.py` L350 (`1` operator, inside `suite3_base_m2_m3()`):** `assert fact(6) == 720 and fact(6) // (fact(2) * fact(2)) == 180` — exact integer division `720 // 4 == 180` (`720 % 4 == 0`).
  - Zero silent floor-truncation bugs exist anywhere in [verify.py](verify.py).
- **Semantic substance (PASS):** Suites 1–4 independently verify Lemma 1 (`125` tuples across $N=2..6$ plus $N=0,1$), Theorem 1's exact `[t^1]` FOC polynomial coefficient and $y^2 S_1 - S_2$ identity (`60` tuples plus $y=0, x_1=0, S_2'=0$ checks), Lemma 2's $M_2 = 1/1458$ and $p_3 - M_2 = 4409/8100000000$ bounds (`91`-point grid + derivative sign), and brute-force $O(n^6)$ counting of `124365` on `14` layered hosts ($n = 6..10$) plus asymptotic convergence to `10/81`, with zero tautological stubs.

---

## 4. Formatting, Hygiene, and Non-Blocking Nits

- **[PROOF.md](PROOF.md) (115 lines, PASS):** Balanced math delimiters (`40` `$$`, `430` single-`$`); valid relative links `[TARGET.md](TARGET.md)` and `[verify.py](verify.py)`; zero raw TeX source refs, zero absolute home paths, zero local-filesystem URI links, zero stray at-signs, zero internal workflow leaks.
- **[TARGET.md](TARGET.md) (48 lines, PASS):** Balanced math delimiters (`0` `$$`, `94` single-`$`); valid relative links `[PROOF.md](PROOF.md)` and `[verify.py](verify.py)`; zero raw TeX source refs, zero absolute home paths, zero local-filesystem URI links, zero stray at-signs, zero internal workflow leaks outside exempt YAML `status:`/`owner:`.
- **Non-blocking cosmetic nits (`3`):**
  - **N1 (`verify.py` L35–L47, L138–L140):** `q_div(a, b)` forwards `(b[1], b[0])` to `q_mul` without re-normalizing the sign if `b[0] < 0` (harmless here since `q_div` is invoked only at L369 with positive `q(2)`), and `ast_self_audit()` guards `ast.Pow` (`**`) but omits `"pow"` from `forbidden_names` (externally verified absent in `verify.py`).
  - **N2 (`PROOF.md` L103):** Writes *"symmetric under dropping zero coordinates"* where *"invariant under dropping zero coordinates (preserving relative order)"* is more precise.
  - **N3 (`TARGET.md` L40, L47):** Body L47 retains draft label `` `candidate` `` alongside *"Conjecture 4.6 refuted"*, and L40 uses informal receipt shorthand `0 OA credits` (harmless; [PROOF.md](PROOF.md) itself has zero workflow shorthand).

**Final Verdict:** **`PASS`** (`blockers=0`, `nits=3`).
