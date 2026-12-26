# Blind Pro Audit (Pass 1) — `cavenagh-ejc1118-k3-join-i-edgemagic`

- **Auditor:** `audit-4` (`auto` / Gemini Pro Next, strictly blind — read ONLY `TARGET.md`, `PROOF.md`, and `verify.py`; did not read `notes/`)
- **Timestamp (UTC):** `2026-12-26T05:59:00Z`
- **Verdict:** **`PASS`**

## Executive Summary

The proof in `PROOF.md` is **mathematically complete, self-contained, and airtight**, settling the 20-year-old open problem of Cavenagh, Combe, and Nelson (*Electron. J. Combin.* **13**, 2006, `#R92`, Section 5, p. 18) in the negative: **there does not exist an edge-magic $\mathbb{Z}$-labelling of $K_3 + \mathcal{I}$**. Every lemma, parity/modular case (Cases 1–4), sign, Laurent-polynomial identity, and edge case was independently re-derived and verified without finding any mathematical gap. One harmless 1-character prose typo (`PROOF.md:185`, "$-mt \in I_V$" where "$mt \in I_V$" is intended; the actual congruence immediately following is exact) is recorded below as a non-blocking cosmetic note. Both `TARGET.md` and `PROOF.md` pass all hygiene/parser checks, and `verify.py` passes pure-integer AST verification and exits `0`.

---

## 1. Primary Source Verification

- **Downloaded VoR PDF:** `https://www.combinatorics.org/ojs/index.php/eljc/article/download/v13i1r92/pdf` (`HTTP 200`, `195,841` B, `19` pp., SHA-256 `1e334cdb8e5cfb7600cbe20ab9d636410626156f233e1800d3e3241497ba427b` — exact match to `TARGET.md:13`).
- **Metadata verified (p. 1):** Nicholas Cavenagh, Diana Combe, and Adrian M. Nelson, *"Edge-magic group labellings of countable graphs"*, *The Electronic Journal of Combinatorics* **13** (2006), `#R92`, 19 pp.; Submitted: May 18, 2006; Accepted: Sep 22, 2006; Published: Oct 27, 2006; MSC `05C78`; Diamond OA, no license suffix printed on PDF. Exact match to `TARGET.md` and `PROOF.md`.
- **Verbatim open problem (Section 5, p. 18):**
  > *We conclude with the following open problem:*
  > **Does there exist an edge-magic $\mathbb{Z}$-labelling of $K_3 + \mathcal{I}$?**
  > *Note that by Corollary 45 there is no such labelling in which the vertices of $K_3$ are labelled with consecutive integers.*
  Exact verbatim match in `TARGET.md:23–25` and `PROOF.md:6–8`.
- **Exact definitions verified (pp. 1–2, 5, 8–10, 17–18):**
  - *Countable* means countably infinite; simple graphs (no loops, no multiple edges).
  - *Edge-magic $\mathbb{Z}$-labelling:* bijection $\lambda : V \cup E \to \mathbb{Z}$ (all integers including $0$ and negative integers; total labelling, not super edge-magic) with constant edge weight $\lambda(x) + \lambda(xy) + \lambda(y) = k \in \mathbb{Z}$ for every $xy \in E$.
  - $K_3 + \mathcal{I}$: join of $K_3$ with the countably infinite empty graph $\mathcal{I}$.
  - Theorem 14 (pp. 9–10), Corollary 43 (p. 17), Corollary 45 (p. 17), Example 46 (p. 18), Example 11 (pp. 7–8) all verified against the PDF.

---

## 2. Adversarial Line-by-Line Mathematical Audit of `PROOF.md`

### 2.1 Setup and Eventual Periodicity (`PROOF.md:20–56`, Lemma 1)
- **Partition equivalence (`eq. (1)`):** Since $v_1, v_2, v_3$ are distinct, $d_i := k - v_i$ are pairwise distinct, so $D(\lambda) := \gcd(d_2 - d_1, d_3 - d_1) \ge 1$ is strictly positive. Edge labels of $K_3$ are $k - v_i - v_j = d_i + d_j - k$, giving $|F| = 6$ by injectivity of $\lambda$, and cross-edges give $\bigsqcup_{i=1}^3 (d_i - I_V)$. Bijectivity $\lambda : V \cup E \to \mathbb{Z}$ is strictly equivalent to $(1)$. Translation $\lambda \mapsto \lambda + t$ shifts $k \mapsto k + 3t$, $d_i \mapsto d_i + 2t$, preserving $D(\lambda)$. **Exact.**
- **Lemma 1 (`PROOF.md:38–56`):** Splitting $p(z)$ on $x \ge 0$ and $q(z)$ on $x \le -1$ cleanly avoids double-counting $0$. Equations $(3)$ hold with $r, s \in \mathbb{Z}[z, z^{-1}]$, determinant $d(z) d(z^{-1}) - 1 \neq 0$ (leading term $z^{d_{\max} - d_{\min}}$ with $d_{\max} - d_{\min} \ge 2$). The self-contained pigeonhole proof of eventual periodicity of $\{0, 1\}$-coefficient rational series (`PROOF.md:53`) handles $\ell = 0$, $\ell \ge 1$, and $N = 0$ cleanly. Choosing $K$ a positive multiple of $M$ above $\max(K_0, |d_i|, \max_{y \in F}|y|)$ yields $(2)$ with $u, v \in \mathbb{Z}[z, z^{-1}]$ (integer coefficients preserved by division by monic-up-to-sign $1 - z^M$), and evaluating $(2)$ at $z = 1$ gives $3|C| + |B| = 3|B| + |C| = M \implies |B| = |C| = \mu \ge 1$, $M = 4\mu$. **Exact.**

### 2.2 Coupled Parity Identity & Middle-Window Identity (`PROOF.md:60–118`, Lemmas 2–3)
- **Lemma 2 (`PROOF.md:64–91`):** Verified all signs, derivatives at $w = -1$, $g'_{M'}(-1) = M'/2$ (including $M' = 2$), $\frac{d}{dw} d'(w^{-1})|_{w=-1} = -\gamma$, $\varepsilon = d'(-1) \in \{\pm 1\}$, $(5)$, linear combinations yielding $u_1(-1) - \varepsilon v_2(-1) = v_1(-1) - \varepsilon u_2(-1) = -(1 - \varepsilon)/2$, alternating sum $\sum_{y = -K'+1}^{K'-1}(-1)^y = -1$ for even $K'$, and final cancellation $T_2(-1) - \varepsilon T_1(-1) = 0$. Crucially, $b_i, \tilde{c}_i \in \mathbb{Z}[w, w^{-1}]$ needs no degree bound (used in Case 3 with $w^{-1} c(w)$ and Case 4b when $\deg \tilde{c}_r = M'$). **Exact.**
- **Lemma 3 (`PROOF.md:95–118`, including `PROOF.md:105`):** Independently verified every exponent bound on `PROOF.md:105` (with $\max \emptyset = -\infty$ if $F_2 = \emptyset$, and in all applications $|F| = 6$, $|F_r| = 3$), verified term-by-term coefficient identity $[w^n](r_1(w) + s_2(w^{-1})) = -\mathbf{1}[n = 0] - \mathbf{1}[n \in F_2]$ for every $n \in \mathbb{Z}$ (yielding $r_1(w) + s_2(w^{-1}) = -1 - f_2(w)$ without any analytic convergence issue), verified the rational identity $\frac{1}{1 - w} + \frac{1}{1 - w^{-1}} = 1$ in $\mathbb{Q}(w)$, verified substituting $(4)$ (with $w \mapsto w^{-1}$ in the second equation giving $g_{M'}(w^{-1})/(1 - w^{-M'}) = 1/(1 - w^{-1})$), and verified $\frac{w^{K'}}{1 - w} + \frac{w^{-K'}}{1 - w^{-1}} = -\sum_{y = -K'+1}^{K'-1} w^y$. **Exact.**

### 2.3 Elimination of All Four Parity Classes (`PROOF.md:120–200`, Cases 1–4)
- **Case 1 ($e_d = 3$, `PROOF.md:124–129`):** Translating by $+1$ when $k$ is odd makes $k$ even while keeping $d_i$ even and $D(\lambda)$ invariant. Then $F \subseteq 2\mathbb{Z}$, and for $y \in 2\mathbb{Z}$, $d_i - y \in 2\mathbb{Z}$ automatically, so restricting $(1)$ to $2\mathbb{Z}$ and halving gives a valid partition of $\mathbb{Z}$ with $|F'| = 6$ (and $I'_V$ is necessarily countably infinite since $|F'| + 4|I'_V| = \infty$), yielding an edge-magic $\mathbb{Z}$-labelling $\lambda'$ of $K_3 + \mathcal{I}$ with $D(\lambda') = D(\lambda)/2 < D(\lambda)$, contradiction. **Exact.**
- **Case 2 ($e_d = 1$, `PROOF.md:131–140`):** Lemma 2 gives $2 T(-1) = 0 \implies T(-1) = 0$; Lemma 3 at $w = -1$ gives $(-1 + 1) I_{\mathrm{mid}}(-1) + T(-1) = -f(-1)$, hence $f(-1) = 0$. Direct parity computation on $(d_1, d_2, d_3) \equiv (0, 1, 1) \pmod 2$ gives $f(-1) = -2(-1)^k = \pm 2 \neq 0$, contradiction. **Exact.**
- **Case 3 ($e_d = 2$, `PROOF.md:142–157`):** Lemma 3 at $w = 1$ gives $4|I_{\mathrm{mid}}| + u(1) + v(1) - (2K - 1) = -6 \implies u(1) + v(1) \equiv 1 \pmod 2$. Shifting $(\tilde{d}, \tilde{b}, \tilde{c}) = (w d, b, w^{-1} c)$ produces $\tilde{u} = u$ and $\tilde{v} = w^{-1}(v + 1)$ (using $(w^{-1} - 1) g_M(w) = w^{-1}(1 - w^M)$) with $\tilde{d}(-1) = -1$. Lemma 2 gives $u(-1) - v(-1) = 0$, whence $u(1) + v(1) \equiv u(-1) + v(-1) = 2 u(-1) \equiv 0 \pmod 2$, contradiction. **Exact.**
- **Case 4 ($e_d = 0$, `PROOF.md:159–200`):**
  - *Claim 4a:* $d_i$ all odd $\implies s = v_2(D(\lambda)) \ge 1$, $m = 2^s \ge 2$, $e_2, e_3$ not both even. Taking $t = \min(s, r_M) \ge 1$, every $2^t$-th root of unity $\omega \neq 1$ yields $(1 - 9) b(\omega) = 0 \implies b(\omega) = c(\omega) = 0$. Orthogonality gives equidistribution modulo $2^t$ and $2^t \mid \mu$, forcing $t \le v_2(\mu) = r_M - 2 < r_M \implies t = s$, so $m \mid \mu$, $M' = 4(\mu/m)$ even, $M' \mid K'$. **Exact.**
  - *Claim 4b:* $a \equiv k - d_1 \pmod m$, $a' \equiv d_1 - a \pmod m$. Since $d_1$ is odd and $m$ is even, $a \neq a'$. Verified all four shift identities (`PROOF.md:175–177`), $|F_a| = |F_{a'}| = 3$, restriction of $(1)$ to $(6)$, and tail expansions for both $r = 0$ ($\eta_0 = 0$) and $1 \le r \le m - 1$ ($\eta_r = 1$, including $\deg \tilde{c}_r \le M'$). Applying Lemmas 2–3 at $w = -1$ yields $f_{a'}(-1) - \varepsilon f_a(-1) = 0$ (`eq. (9)`). **Exact.** *(Non-blocking cosmetic typo at `PROOF.md:185`: prose writes "and $-mt \in I_V$ has $(-mt) \bmod M \in C$" instead of "and $mt \in I_V$ has $(-mt) \bmod M \in C$"; the congruence itself and the rest of the proof are completely unaffected.)*
  - *Claim 4c:* Verified $f_a(-1) = (-1)^{q + \delta} \varepsilon$, $f_{a'}(-1) = (-1)^{q + e_2 + e_3} \varepsilon$, and $f_{a'}(-1) - \varepsilon f_a(-1) = \varepsilon (-1)^{q + \delta}((-1)^{e'_1 + e'_2 + e'_3} - \varepsilon)$, which has absolute value $2$ in both parity subcases of $(e'_1, e'_2, e'_3)$, contradicting $(9)$. **Exact.**

---

## 3. `verify.py` Audit, Execution, Clean-Room Checks, and Hygiene

### 3.1 Execution of `verify.py`
Command: `.venv/bin/python -B -W error -u targets/cavenagh-ejc1118-k3-join-i-edgemagic/verify.py`
- **Exit code:** `0`
- **Bytecode check (`find ... -name "__pycache__" -o -name "*.pyc"`):** `0` files.
- **Verbatim stdout:**
```text
AST_SELF_AUDIT=PASS nodes=5132
CASES_2_3_EXHAUSTIVE_OK M=4,8,12 e1=856 e2=856
CASE_1_DESCENT_OK tested=24
CASE_4_CYCLOTOMIC_AND_COUPLED_OK pairs=44 f_checks=2356
POSITIVE_EXAMPLES_EX46_COR43_OK
ALL_CHECKS_PASSED
```

### 3.2 Independent External AST Audit of `verify.py` (`569` lines)
- **Imports:** `['ast', 'sys']` only.
- **Disallowed constants / names:** `bad_const = []`, `bad_names = []` (zero `float`, `complex`, `Decimal`, `Fraction`, `divmod`, `pow`, `round`, `eval`, `exec`, `compile`, `__import__`).
- **Exact operator inventory across all `BinOp`, `AugAssign`, `UnaryOp`:**
  - `BinOp`: `{'Add': 61, 'Mult': 20, 'Sub': 68}` (zero `Div`, `FloorDiv`, `Mod`, `Pow`, shifts, or bitwise ops).
  - `AugAssign`: `{'Add': 17, 'Sub': 2}` (zero disallowed ops).
  - `UnaryOp`: `{'Not': 3, 'USub': 65}` (zero `Invert`).
- **Coverage assessment:** Non-tautological exact-integer verification covering exhaustive small-modulus checks for Cases 2–3 (`M = 4, 8, 12`, 856 + 856 instances), Case 1 descent (even/odd $k$), Case 4a cyclotomic vanishing mod $z^{2^{j-1}} + 1$ and Case 4b–4c coupled parity checks (`M = 8, 16, 24, 32, 64` including negative $d_i$), and consistency with Example 46 and Corollary 43.

### 3.3 Independent Zero-Shared-Code Clean-Room Checks
All four independent clean-room checks passed:
1. **`CLEANROOM_1_M12_ED0_IMPOSSIBLE: PASS`** — Verified Claim 4a's non-trivial prediction exhaustively: at $M = 12$ ($\mu = 3$ odd, so $2 \mid m \mid \mu$ is impossible), all $20 \times \binom{12}{3} = 4,400$ odd-triple / subset candidates yield `0` valid $(B, C)$ pairs.
2. **`CLEANROOM_2_M8_ED0_EQUIDIST: PASS`** — Verified exhaustively at $M = 8$ ($\mu = 2$) that all `64` valid $(d, B, C)$ with $e_d = 0$ are strictly equidistributed modulo $2$.
3. **`CLEANROOM_3_EX11_AND_K2K1_LEMMA23: PASS`** — Attempted to break Case 3 using $(K_2 \sqcup K_1) + \mathcal{I}$ ($|F| = 4$ even) from Theorem 23 / Corollary 43: confirmed $k = -4$ ($e_d = 2$) genuinely collides (`40` bad points in $[-40, 40]$) as Case 3 predicts, while $k = -3$ ($e_d = 1$) gives a valid labelling with $f(-1) = 0 = T(-1)$ satisfying Lemmas 2–3 identically (with $I_{\mathrm{mid}} = \{-1, 3, 7\}$ at $K = 8$); also confirmed Example 11(ii) ($P_2 + \mathcal{I}$, $k = 1$).
4. **`CLEANROOM_4_DEG_C_EQ_MP: PASS`** — Verified Lemma 2 directly on a coupled instance with $\deg \tilde{c}_1 = M' = 4$ (boundary case $M' - 1 \in C_r$ with $\eta_r = 1$), confirming $T_2(-1) - \varepsilon T_1(-1) = 0$.

### 3.4 Hygiene & Metadata Checks (`TARGET.md` and `PROOF.md`)
- **`tools/gen_index.parse_target_md(Path("targets/cavenagh-ejc1118-k3-join-i-edgemagic/TARGET.md"))`:** Parses cleanly with `source`, `status: candidate`, `owner: scout-1`, `updated: 2026-12-26T05:43:32Z`, and `identifiers: ['doi:10.37236/1118', 'zbl:1111.05085', 'eudml:127272', 'emis:5328']`.
- **Math delimiter parity (after stripping code spans and `\$`):**
  - `TARGET.md` (`50` lines): `$$ = 0` (even), `$ = 110` (even) — **PASS**.
  - `PROOF.md` (`210` lines): `$$ = 86` (even), `$ = 1014` (even) — **PASS**.
- **Forbidden strings / leaks:** `0` matches in both `TARGET.md` and `PROOF.md` for `file://`, `notes/`, `## Literature Check`, `OpenAlex`, custom TeX macros, or agent telemetry (only `owner: scout-1` in `TARGET.md:4` YAML front-matter, as required by `gen_index.py`).
- **`## Scope and Non-Claims`:** Present and accurate in both `TARGET.md:47–50` and `PROOF.md:204–210` — **PASS**.
