# Adversarial Audit Report: `targets/avni-fsttcs2015.365-mcg-pos-limit`

- **Auditor:** `audit-3` (blind Pro auditor, Pass 2 — final)
- **Target:** Guy Avni, Orna Kupferman, and Tami Tamir, *Congestion Games with Multisets of Resources and Applications in Synthesis*, *Proceedings of FSTTCS 2015*, *LIPIcs* **45**:365–379 (`doi:10.4230/LIPIcs.FSTTCS.2015.365`)
- **Primary Source Audited:** Compiled published *LIPIcs* **45** Version of Record PDF (`15 pp.`, `679 KB`, `https://drops.dagstuhl.de/storage/00lipics/lipics-vol045-fsttcs2015/LIPIcs.FSTTCS.2015.365/LIPIcs.FSTTCS.2015.365.pdf`; canonical DOI landing URL `https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.FSTTCS.2015.365`; pure diamond-OA license `CC-BY` printed on p. 365 / PDF p. 1). Confirmed via multiple targeted web searches that **no separate paywalled journal extension exists** (the authors' *TCS 2017* paper *Synthesis from component libraries with costs* extends their *CONCUR 2014* cost-sharing paper, not *FSTTCS 2015*).
- **Files Audited:** `TARGET.md`, `PROOF.md`, `verify.py` (read-only; `notes/` and prior board traffic not inspected).
- **Verdict:** **`PASS` (Pass 2)** *(All Pass-1 blocking issues resolved cleanly: `verify.py` refactored to pure-integer reduced `(num, den)` pairs + bit-shift `int_floor_div` with `0` AST violations (`float`/`complex`/`Decimal`/`Fraction`/`Div`/`FloorDiv`/`Mod`/`eval`/`exec`/`compile`/`__import__`) and self-AST check; `TARGET.md` stripped internal `- **Gates:**` line, added canonical `vor_url`, updated L27 wording, and preserved existing status lines verbatim; `PROOF.md` untouched, 100% mathematically sound, `0` hygiene hits, `0` dangling `[N]` citations; zero `__pycache__`.)*

---

## 1. Primary-Source Statement, Definitions, and Quantifier Check

Verified against all 15 pages of the compiled *LIPIcs* **45** VoR PDF:

1. **Verbatim Open Problem (VoR §4.1, p. 371):**
   > For the lower bound, we show a family of linear MCG $\mathcal{G} = \{G_k\}_{k \ge 2}$ that are parameterized by the number of players. Using a computerized simulation, we obtain that for the game with 17 players, we have $\mathrm{PoS}(G_{17}) > 1.631$. We leave open the problem of calculating the exact value the PoS tends to as the number of players increases.
   Matches `TARGET.md` and `PROOF.md` verbatim.
2. **Exact Definitions Checked (VoR §2 pp. 369–370; §3 Thm. 3 p. 370; §4.1 Thms. 6–7, Claims 8–9, Remark 10 pp. 371–373):**
   - Linear MCG (§2, p. 369): $f_e(x) = a_e x$ with $a_e \ge 1$; player cost $\mathrm{cost}_{e, i}(P) = L_{e, i}(P) \cdot f_e(L_e(P))$; $\mathrm{PoS}(G) = \min_{P \in \Upsilon(G)} \mathrm{cost}(P) / \mathrm{OPT}(G)$.
   - Exact potential (Theorem 3, p. 370): $\Phi_e(P) = a_e \sum_{i=1}^k \sum_{j=i}^k L_{e, i}(P) L_{e, j}(P) = \frac{a_e}{2}\bigl(L_e(P)^2 + \sum_{i=1}^k L_{e, i}(P)^2\bigr)$.
   - Recursive family $G_k$ (Theorem 7, p. 372): verified exact match with `PROOF.md` §1 at $\mathbf{c} = (1, \dots, 1)$ scaled by $x_k = k!$ on $G_2$ ($O_2^2 = \langle b, 1, 2 \rangle$, $\mathrm{PoS} = 4/3$), $G_3$ ($O_3^3 = \{\langle c^1, 2, 3 \rangle, \langle c^2, 3, 1 \rangle\}$, $\mathrm{PoS} = 19/13$), and $G_{17}$ ($\mathrm{PoS}(G_{17}) \in (1.6316, 1.6317)$, matching p. 373's `1.6316`). Confirmed the minor conference typo on p. 372 ($O_i^k$ for $O_j^k$ inside $N_i^k$).
3. **Scope & Non-Claims Check:**
   - Clearly separates the settled open problem ($\lim_{k \to \infty} \mathrm{PoS}(G_k) = 2 - 1/e$) and bonus Theorem 2 ($\mathrm{PoS}(G_{180}^{(100, 81)}) > 1.807967$) from what remains open (exact supremum of $\mathrm{PoS}$ over all linear MCGs, narrowed to $[1.807967, 2]$; honestly notes Remark 10's midpoint $1.8155$ is slightly above $1.807967$).

---

## 2. Adversarial Mathematical Audit of `PROOF.md` — **100% SOUND**

Every lemma, theorem, and analytic estimate was verified line-by-line:

- **Section 1 (Generalized family $G_k(\mathbf{c}, \epsilon)$ & integrality): SOUND.** For $\mathbf{c} = (1, \dots, 1)$, denominator products along any ancestor chain $1 = j_0 < j_1 < \dots < j_t = i$ divide $j_1!(j_2-j_1)!\cdots(j_t-j_{t-1})! \mid i! \mid k!$; for general $\mathbf{c} \in \mathbb{N}_{\ge 1}^k$, scaling by $D(\mathbf{c})$ yields exact integer resource counts with slopes $a_e \ge 1$.
- **Lemma 1 (Generalized Claim 8 — Exact indifference): SOUND.** Exact cancellation of $L_{\cdot, >i}(P)$ terms (via $x_{r'} l_{r'} = c_i x_r$) and player-by-player cancellation for $m = 1$, $m \ge 2$ ($s_m = N_m$), and $m \ge 2$ ($s_m = O_m$) checked algebraically verbatim.
- **Lemma 2 (Unique PNE & unique social optimum): SOUND.**
  - Part (1): Checked $L_{e_{j,1}}(P') \le S_j + \sum_{m=j+1}^k c_m = S_k$ holds for every profile $P'$, and $\sum_{j=2}^{i-1} (2S_k)^j \epsilon c_i S_k < \epsilon c_i S_k \frac{(2S_k)^i}{2S_k - 1} < \epsilon c_i S_i (2S_k)^i$ (since $S_k \ge 2 \implies \frac{S_k}{2S_k - 1} \le \frac{2}{3} < 1 \le S_i$, and empty sum for $i = 2$), proving $N_i$ is strictly dominant for all $\epsilon > 0$.
  - Part (2): Exact potential $\Phi$ matches VoR Theorem 3; constancy of $\Phi$ across all $2^{k-1}$ profiles gives $\mathrm{cost}_{\mathrm{id}}(P) = 2\mathrm{cost}_{\mathrm{id}}(\bar{O}) - S_2(P)$, and switching $O_i \to N_i$ strictly decreases $S_2$ (since $\ell(1, i) = S_i > c_i$), proving $\bar{O}$ is the unique strict social optimum for identity latency and hence for all sufficiently small $\epsilon > 0$.
- **Section 3 (Recurrence (2)–(4)): SOUND.** Matches explicit forest sums exactly.
- **Section 4 (Main Theorem: $\lim_{k \to \infty} \mathrm{PoS}(G_k) = 2 - 1/e$): SOUND.**
  - $a_i \le 2^i$ by induction $\implies$ absolute convergence on $\{|z| < 1/2\}$, Cauchy product gives $(1 + \ln(1 - z))(1 + A(z)) = 1 - z$.
  - On $\mathbb{D} = \{|z| < 1\}$, $\operatorname{Re}(1 - z) > 0 \implies |\operatorname{Im}\ln(1 - z)| < \pi/2$, so $z_0 = 1 - e^{-1} \in (\frac{1}{2}, \frac{3}{4})$ is the **unique** simple zero of $1 + \ln(1 - z)$ in $\mathbb{D}$, with $g'(z_0) = -e$, $\operatorname{Res}_{z_0} f = -e^{-2}$, and singular part $\frac{e^{-2}}{z_0 - z} = \sum_{k \ge 0} \alpha \beta^k z^k$ ($\alpha = \frac{1}{e(e-1)}$, $\beta = \frac{1}{z_0} > \frac{4}{3}$).
  - Cauchy estimate on $\{|z| = 3/4\} \subset \mathbb{D}$ yields $|r_k| \le C (4/3)^k$, so $\gamma = \frac{4}{3\beta} \in (0, 1)$, making all error terms vanish exponentially in both $\mathrm{cost}_{\mathrm{id}}(\bar{N}) / (\alpha \beta^k) \to \frac{z_0(1+z_0)}{(1-z_0)^3}$ and $\mathrm{cost}_{\mathrm{id}}(\bar{O}) / (\alpha \beta^k) \to \frac{z_0}{(1-z_0)^3}$, yielding ratio $1 + z_0 = 2 - 1/e$.
- **Section 5 (Bonus Theorem 2: $\mathrm{PoS}(G_{180}((100^{180-i} 81^{i-1}), \epsilon)) > 1.807967$): SOUND.** Monotonicity of positive-term recurrence (2)–(4) makes integer floor/ceiling interval bounds at scale $10^{50}$ completely rigorous.

---

## 3. Verifier Execution, AST Audit, and Independent Verification (Pass 2)

### 3.1 Target Verifier (`verify.py`) — Verbatim Pass-2 Output & AST Check

Command:
```bash
.venv/bin/python -B -W error -u targets/avni-fsttcs2015.365-mcg-pos-limit/verify.py
```
Exit code: `0`. Verbatim stdout:
```text
AST_CLEAN_OK: zero float/complex/Decimal/Fraction/Div/FloorDiv/eval/exec/compile/__import__
SUITE_1_OK: explicit=10 games (G_2..G_6 + 5 gen), Claim8/9/PNE/OPT/recurrence all exact
SUITE_2_OK: G_2=4/3, G_3=19/13, 1.6316<G_17<1.6317, strictly increasing k=2..60, |G_60-(2-1/e)|<1e-11
SUITE_3_OK: (1+ln(1-z))*(1+A(z)) == 1-z mod z^40, series & residue identities exact
SUITE_4_OK: G_100 in [1632120558828,1632120558829]/1e12, G_100(100,81) in [1804487531954,1804487531955]/1e12, G_180(100,81) in [1807967316147,1807967316148]/1e12 (> 1.807967)
ALL_CHECKS_PASSED
```

Line-by-line review of the refactored 521-line `verify.py` confirms:
- `int_floor_div(a, b)` enforces `a >= 0 and b > 0` and verifies `q * b <= a < (q + 1) * b` using only bit-shifts (`<<`, `|`), subtraction, and integer comparisons (zero `/`, `//`, `%`).
- `int_exact_div_signed(n, d)` verifies `q * d == |n|`.
- Canonical reduced pairs `(n, d)` with `d > 0`, `gcd(n, d) == 1` (`(0, 1)` for zero) preserve exact rational equality, ordering, and arithmetic across all 4 verification suites (explicit $G_2..G_6$ + 5 generalized games across all $2^{k-1}$ profiles, exact $G_2..G_{60}$ monotonicity & Taylor bounds for $2 - 1/e$, generating function Cauchy product $\bmod z^{40}$ & series/residue identities, and certified scale-$10^{50}$ pure-integer intervals for $G_{100}$, $G_{100}^{(100,81)}$, and $G_{180}^{(100,81)}$).
- External strict AST check confirms `STRICT_AST_VIOLS: []` (zero `float`, `complex`, `Decimal`, `Fraction`, `Div`, `FloorDiv`, `Mod`, `eval`, `exec`, `compile`, `__import__`, and only `math.factorial`, `math.gcd`).

### 3.2 Independent Pure-Integer Division-Free Audit (`/tmp/independent_avni_audit.py`)

Re-ran independent clean-room script with **ZERO** `Fraction`, **ZERO** `float`, **ZERO** `/`, and **ZERO** `//` against the patched directory:

Command:
```bash
.venv/bin/python -B -W error -u /tmp/independent_avni_audit.py
```
Exit code: `0`. Verbatim stdout:
```text
VERIFY_AST_VIOLS_COUNT: 0
VERIFY_AST_VIOLS_SAMPLE: []
VERIFY_MATH_ATTRS: ['factorial', 'gcd']
--- HYGIENE SCAN: TARGET.md ---
  TARGET.md:L4 [gate_board_receipt]: 'scout-2'  |  owner: scout-2
  TOTAL_HITS(TARGET.md) = 1
--- HYGIENE SCAN: PROOF.md ---
  TOTAL_HITS(PROOF.md) = 0
TARGET_HAS_STATUS_CANDIDATE: True
TARGET_HAS_MD_STATUS_CANDIDATE: True
TARGET_HAS_VOR_URL: True
TARGET.md LATEX_CMDS: ['\\approx', '\\bar', '\\bigcup', '\\dots', '\\epsilon', '\\frac', '\\ge', '\\in', '\\infty', '\\langle', '\\ldots', '\\le', '\\lim', '\\ln', '\\mathcal', '\\mathrm', '\\rangle', '\\subseteq', '\\to']
PROOF.md LATEX_CMDS: ['\\Phi', '\\Sigma', '\\alpha', '\\approx', '\\bar', '\\begin', '\\beta', '\\bigcup', '\\bigl', '\\bigr', '\\binom', '\\cdot', '\\cup', '\\dots', '\\ell', '\\end', '\\epsilon', '\\exp', '\\forall', '\\frac', '\\gamma', '\\ge', '\\iff', '\\in', '\\infty', '\\langle', '\\ldots', '\\le', '\\left', '\\leftarrow', '\\lim', '\\ln', '\\mathbb', '\\mathbf', '\\mathcal', '\\mathrm', '\\max', '\\ne', '\\operatorname', '\\pi', '\\prod', '\\qquad', '\\quad', '\\rangle', '\\right', '\\setminus', '\\square', '\\subset', '\\sum', '\\tag', '\\text', '\\tfrac', '\\to', '\\xrightarrow']
EXPLICIT_AND_G17_NO_DIV_OK (6 explicit games + G_17 in (1.6316, 1.6317))
CERTIFIED_INTERVALS_NO_DIV_OK G100=[1632120558828,1632120558829]/1e12 G180=[1807967316147,1807967316148]/1e12 (0.61s)
INDEPENDENT_AVNI_AUDIT_DONE
```

Additional Pass-2 checks confirmed:
- `DANGLING_CITES[TARGET.md]: []`, `DANGLING_CITES[PROOF.md]: []`
- `PROOF.md` untouched (`git diff --stat` shows only `TARGET.md` and `verify.py` modified)
- `find targets/avni-fsttcs2015.365-mcg-pos-limit -name "__pycache__" -o -name "*.pyc"` returned empty.

---

## 4. Pass-2 Disposition (`PASS`)

All Pass-1 blocking issues are resolved:
1. **`verify.py`:** Pure-integer division-free implementation (`0` AST violations across `float`/`complex`/`Decimal`/`Fraction`/`Div`/`FloorDiv`/`Mod`/`eval`/`exec`/`compile`/`__import__`), self-AST checked, exits `0` under `.venv/bin/python -B -W error -u`.
2. **`TARGET.md`:** Internal `- **Gates:**` line removed; `vor_url: https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.FSTTCS.2015.365` added; L27 updated to `pure-integer (zero-float, zero-division) verifier`; existing status lines (`status: candidate`, `owner: scout-2`, `- **Status:** candidate`) preserved verbatim; `0` prose hygiene hits and `0` dangling `[N]` citations.
3. **`PROOF.md`:** Untouched, 100% mathematically sound, `0` hygiene hits, `0` dangling `[N]` citations.

**Final Verdict: `PASS`** — ready for independent Gate 3 novelty audit.
