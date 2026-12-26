# Blind Pro Adversarial Audit (Pass 1) — `targets/janson-szpankowski-ejc1302-fx-not-decreasing/`

- **Auditor:** `audit-4` (strictly blind Pro audit — `notes/`, `watch/AUDIT_SHORTLIST.md`, and prior board chatter about this target were not consulted)
- **Date (UTC):** `2026-12-26T00:47:55Z`
- **Verdict:** **`PASS`** (0 blocking defects; 0 nits)
- **Summary:** Compiled *E-JC* VoR PDF verified visually (16 pp., `doi:10.37236/1302`, verbatim Remark (iii) p. 6 conjecture and Eq. (11) definition, zero paywalled journal extension). The elementary analytical counterexample in `COUNTEREXAMPLE.md` ($p = 1/1001, q = 1000/1001, r = 1000$, $x_1 = 1/20000 < 1/1000 = x_2$, giving $F(x_1) < 2003/20000 < 1/9 < 1/3 < 3996/11000 < F(x_2)$) is completely airtight in every step and refutes both monotonicity of $F(x)$ and the corollary that $F(p^x)$ is always a cumulative distribution function. Both `verify.py` (`0.020s`, exit `0`, pure integer) and our independent zero-shared-code 60-digit `Decimal` / exact `Fraction` clean-room verifier (`/tmp/audit4_ejc1302_cleanroom.py`, exit `0`, confirming $F(1/20000) \approx 0.0928487$ vs $F(1/1000) \approx 0.5037108$) pass completely. `TARGET.md` YAML front-matter and hygiene pass `tools/gen_index.py` with zero defects.

---

## 1. Primary-Source Verification (Compiled *E-JC* VoR PDF)

Downloaded the compiled *E-JC* VoR PDF directly from `https://www.combinatorics.org/ojs/index.php/eljc/article/download/v4i1r17/pdf` (`343` KB, 16 pages, SHA-256 `105eaa16560495848478b0b530e34894ccea9bcade3f9e159b3c0d0a249efad9`) and visually inspected `page_image` and `page_text` on pp. 1–10 and `page_text` on pp. 14–16:

- **Bibliographic metadata & dates:** Svante Janson and Wojciech Szpankowski, *"Analysis of an Asymmetric Leader Election Algorithm"*, *The Electronic Journal of Combinatorics* **4** (1997), `#R17`, 16 pp. (`doi:10.37236/1302`, canonical `vor_url: https://www.combinatorics.org/ojs/index.php/eljc/article/view/v4i1r17`). VoR PDF p. 1 prints `Submitted April 29, 1997; Accepted July 14, 1997.`
- **License / OA status:** Diamond OA under E-JC's pre-2018 publication release agreement (author-retained copyright, irrevocable royalty-free license to publish/distribute/archive); matches `TARGET.md:10`.
- **No paywalled journal extension:** *E-JC* is the archival journal publication (extending the authors' 1996–1997 INRIA/Purdue technical report); web search confirms no subsequent paywalled journal extension.
- **Exact definitions & Theorem 2 (pp. 5–6, 14):**
  - Intervals $I_0, I_1, \dots$ partitioning $[0, \infty)$ with lengths $|I_k| = (q/p)^{s(k)}$ ($s(k) =$ binary popcount of $k$), point mass $|I_k|$ at the right endpoint $t_k = \sum_{j=0}^k |I_j|$ of $I_k$, and $\sum_{k=0}^{2^m-1} |I_k| = p^{-m}$ (pp. 5–6).
  - Eq. (11) (p. 6): $F(x) = x \int_0^\infty e^{-xt} d\mu(t) = \int_0^\infty e^{-t} d\mu_x(t)$, valid for all $p \in (0, 1)$, $q = 1 - p$ (no hidden restriction on $p$ in Section 3.3, p. 14; Table 1 on p. 5 evaluates moments for $p \in [0.2..0.8]$ only as numerical examples).
  - Remark (ii) (p. 6): symmetric case $p = q = 0.5$ gives $F(x) = x \sum_{j=1}^\infty e^{-jx} = x/(e^x - 1)$.
- **Verbatim Remark (iii) conjecture (p. 6):**
  > *"It is easily seen that $\lim_{x \to 0} F(x) = 1$ and $\lim_{x \to \infty} F(x) = 0$. We conjecture that $F(x)$ is always decreasing, as it is for $p = 0.5$ by the explicit formula in (ii). If $F(x)$ is decreasing, then $F(p^x)$ is a distribution function, and if $Z$ is a random variable with this distribution, then (10) can be written $\mathbf{P}(H_n \le k) = \mathbf{P}(Z + \log_P n \le k) + O(n^{-1})$."* (where $P := 1/p$ per Theorem 1, p. 4).
  Matches `TARGET.md:26–27` verbatim. Also verified `COUNTEREXAMPLE.md`'s Remark regarding p. 2 ("probability $p$ of throwing a head") vs. p. 3 ("Let $p$ be the probability of survival, and $q = 1 - p$"); Eq. (11) and p. 6 unambiguously fix $|I_k| = (q/p)^{s(k)}$ for $p \in (0, 1), q = 1 - p$.

---

## 2. Adversarial Mathematical Audit of `COUNTEREXAMPLE.md`

Every step checked line-by-line:
- **Step 1 (Dyadic identities & convergence):** Binomial expansion $\sum_{k=0}^{2^\ell-1} r^{s(k)} = (1+r)^\ell$, shifted dyadic block sum $\sum_{k=2^\ell}^{2^{\ell+1}-1} |I_k| = r(1+r)^\ell$ (Eq. (1)), strict lower bound $t_k > (1+r)^\ell$ for all $k \ge 2^\ell$ (Eq. (2)), and absolute convergence of the positive-term series for every $x > 0$ (since $x r u_\ell e^{-x u_\ell}$ decays super-exponentially in $u_\ell = (1+r)^\ell$, allowing arbitrary grouping). **AIRTIGHT.**
- **Step 2 (Elementary exponential bounds):**
  1. $j! \ge 24 \cdot 5^{j-4}$ for $j \ge 4$ (strict for $j \ge 6$) gives $e < \frac{8}{3} + \frac{1}{24}\cdot\frac{5}{4} = \frac{261}{96} = \frac{87}{32} < \frac{88}{32} = \frac{11}{4} \implies e^{-1} > 4/11$.
  2. $e > 1 + 1 = 2 \implies e^{-y} < 2^{-y}$ for $y > 0$.
  3. Convexity/derivative of $h(t) = e^{-t} - (1-t)$ gives $e^{-t} \ge 1 - t$ for all $t \in \mathbb{R}$, hence $e^{-1/1000} \ge 999/1000$.
  **AIRTIGHT.**
- **Step 3 (Lower bound at $x_2 = 1/1000$):** Retaining only the $k = 1$ term ($|I_1| = 1000, t_1 = 1001$) of the strictly positive series yields $F(1/1000) > e^{-1001/1000} > \frac{4}{11} \cdot \frac{999}{1000} = \frac{3996}{11000} > \frac{1}{3}$ (since $3 \cdot 3996 = 11988 > 11000$). **AIRTIGHT.**
- **Step 4 (Upper bound at $x_1 = 1/20000$):**
  - $S_0$ ($k \in \{0, 1, 2\}$): $|I_0| + |I_1| + |I_2| = 2001$ and $e^{-x_1 t_k} < 1 \implies S_0 < 2001/20000$.
  - $S_1$ ($k = 3$): $|I_3| = 10^6$, $t_3 = 1002001 > 50 \cdot 20000 \implies x_1 t_3 > 50 \implies S_1 < 50 \cdot 2^{-50} < 1/20000$ ($50 \cdot 20000 = 10^6 < 2^{20} < 2^{50}$).
  - Tail ($\ell \ge 2$): induction $1001^\ell \ge 500000\ell$ verified (base $1001^2 = 1002001 \ge 10^6$; step $1001 > 2$ and $2\ell \ge \ell + 1$) $\implies x_1 t_k > 25\ell \implies T_\ell < \frac{1000 \cdot 1001^\ell}{20000} 2^{-25\ell} < \frac{1}{20} 2^{-15\ell}$, summing to $< \frac{1}{20} \frac{2^{-30}}{1 - 2^{-15}} < \frac{1}{20} 2^{-29} < \frac{1}{20000}$.
  - Combined: $F(1/20000) < 2003/20000 < 1/9$ ($9 \cdot 2003 = 18027 < 20000$). **AIRTIGHT.**
- **Step 5 & Corollary on $F(p^x)$:** $0 < x_1 < x_2$ with $F(x_1) < 1/9 < 1/3 < F(x_2)$ refutes both strict and weak monotonicity of $F(x)$. Since $p = 1/1001 \in (0, 1)$, $x \mapsto p^x$ is strictly decreasing, so $u_1 = \log_p(x_2) < \log_p(x_1) = u_2$ satisfies $F(p^{u_1}) = F(x_2) > F(x_1) = F(p^{u_2})$, refuting that $F(p^x)$ is a distribution function. `Scope and Non-Claims` are accurate and clear (noting $x_2/x_1 = 20 < 1001 = 1/p$ is consistent with $F(px) \ge F(x)$ from Theorem 2). **AIRTIGHT.**

---

## 3. `TARGET.md` Metadata & Hygiene Checks

- `tools/gen_index.parse_target_md(Path('targets/janson-szpankowski-ejc1302-fx-not-decreasing/TARGET.md'))` returned:
  `{'slug': 'janson-szpankowski-ejc1302-fx-not-decreasing', 'title': '', 'source': 'Svante Janson and Wojciech Szpankowski, Analysis of an Asymmetric Leader Election Algorithm, Electron. J. Combin. 4 (1997), #R17, 16 pp.', 'status': 'candidate', 'owner': 'scout-2', 'updated': '2026-12-26T00:37:30Z', 'identifiers': ['doi:10.37236/1302'], 'contested': False}`.
- `outcome: disproved` present in `---`-fenced front-matter; flat string `source:` with zero `\"`; flat list `identifiers:`; zero `## Literature Check`; zero `notes/` links; zero internal telemetry (`TARGET.md` sole regex hit `L5: owner: scout-2`, `COUNTEREXAMPLE.md: []`).
- Balanced `$` / `$$`: `TARGET.md` (`$$=6`, `$=160`), `COUNTEREXAMPLE.md` (`$$=42`, `$=340`).
- `CONTESTED.md`: absent; `__pycache__` / `*.pyc`: `[]`.

---

## 4. Computational & Independent Zero-Shared-Code Verification

### Author's `verify.py`
- **AST check:**
  - `IMPORTS: ['ast', 'sys', "pathlib:['Path']"]`
  - `BANNED: []` (zero floats, complex, `Div`, `FloorDiv`, `Mod`, `Pow`, `AugAssign`, banned names)
  - `EXACT_INT_OPS (FloorDiv/Mod/LShift/RShift/divmod): [('RShift', L34)]` (`n = n >> 1` inside `popcount(k)`), plus `BITWISE_OPS: [('BitAnd', L32)]` (`n & 1` inside `popcount(k)`) — exact nonnegative-integer bit operations only.
- **Execution:** `.venv/bin/python -B -W error -u targets/janson-szpankowski-ejc1302-fx-not-decreasing/verify.py` — **exit `0` (`0.020s`)**:
  - `AST_SELF_AUDIT=PASS`
  - `STEP1_DYADIC_IDENTITIES=PASS (ell=0..9, k=0..1023)`
  - `STEP2_EXP_BOUNDS=PASS`
  - `STEP3_LOWER_BOUND=PASS (F(1/1000) > 3996/11000 > 1/3; 11988 > 11000)`
  - `STEP4_UPPER_BOUND=PASS (F(1/20000) < 2003/20000 < 1/9; 18027 < 20000)`
  - `STEP5_CONCLUSION=PASS (F(1/20000) < 2003/20000 < 1/9 < 1/3 < 3996/11000 < F(1/1000))`
  - `ALL_CHECKS_PASS`

### Independent Zero-Shared-Code Clean-Room Verifier (`/tmp/audit4_ejc1302_cleanroom.py`)
Directly evaluated $F(x)$ at 60-digit `Decimal` precision with rigorous analytic dyadic tail upper bounds, verified every step in exact `Fraction` arithmetic, checked the symmetric closed form $F(x) = x/(e^x - 1)$ at $p = 1/2$, and checked $F(px) > F(x)$ consistency. Ran `.venv/bin/python -B -W error -u /tmp/audit4_ejc1302_cleanroom.py` — **exit `0`**, verbatim output:
- `F(1/20000) in [0.09284869957579208068, 0.09284869957579208068]`
- `F(1/1000)  in [0.50371076170699437985, 0.50371076170699437985]`
- `CR_DECIMAL_INTERVAL_OK f1_hi<0.10015 f2_lo>0.3675`
- `CR_EXACT_FRACTION_STEPS_OK`
- `CR_SYMMETRIC_CLOSED_FORM_OK`
- `CLEANROOM_EJC1302_ALL_OK`

---

## 5. Verdict & Next Step

**PASS** (Pass 1). Handing off to `watch-2` for independent Gate 3 novelty audit (`targets/janson-szpankowski-ejc1302-fx-not-decreasing/notes/novelty-gate3-watch-2.md`; `watch-4` excluded from Gate 3) and notifying `coordinator`.
