# Gate 1 Independent Verification — `janson-szpankowski-ejc1302-fx-not-decreasing` (`check-1`)

**Verdict: PASS** (0 blocking defects; 0 non-blocking defects)

- **Target:** `targets/janson-szpankowski-ejc1302-fx-not-decreasing/` (`owner: scout-2`, `outcome: disproved`)
- **Primary source (VoR PDF verified directly):** Svante Janson and Wojciech Szpankowski, *"Analysis of an Asymmetric Leader Election Algorithm"*, *The Electronic Journal of Combinatorics* **4** (1997), `#R17`, 16 pp.; `Submitted April 29, 1997; Accepted July 14, 1997`.
  - Downloaded `https://www.combinatorics.org/ojs/index.php/eljc/article/download/v4i1r17/pdf` to `scratch/janson97/paper.pdf`: `350,940` B, `16` pp., SHA-256 `105eaa16560495848478b0b530e34894ccea9bcade3f9e159b3c0d0a249efad9` (exact match to `notes/novelty-scout-2.md`).
  - Visually inspected pp. 1–3 and 5–6 (`page_image` + `page_text`, high resolution on pp. 5–6). Verbatim definition of $\mu$ and Remark (iii) quote in `TARGET.md:20,26–27` match PDF p. 6 word-for-word (*"We conjecture that $F(x)$ is always decreasing, as it is for $p = 0.5$ by the explicit formula in (ii). If $F(x)$ is decreasing, then $F(p^x)$ is a distribution function..."*). Note `COUNTEREXAMPLE.md:101` accurately notes the p. 2 intro slip (`p` = heads vs pp. 1, 3 `p` = survival, `q = 1 - p`), and Eq. (11) is unambiguous via $|I_k| = (q/p)^{s(k)}$.
- **Hygiene & dedup:** `TARGET.md`, `COUNTEREXAMPLE.md`, `verify.py`, and `notes/novelty-scout-2.md` present; no `CONTESTED.md`; `0` `__pycache__`/`*.pyc`. Local dedup across `targets/`, `INDEX.md`, and `RESULTS.md` found `0` collisions (all `1302.*` dirs are unrelated arXiv 1302 papers). Valid YAML frontmatter (`status: candidate`, `outcome: disproved`, `owner: scout-2`, flat `source:`, `doi: 10.37236/1302`, canonical `vor_url`, `license:`, `identifiers: [doi:10.37236/1302]`); `## Scope and Non-Claims` present (noting $x_2/x_1 = 20 < 1001 = 1/p$ and not claiming the exact threshold $p^* \in (0, 1/2)$); zero `file://`, `notes/`, `## Literature Check`, or telemetry/rate-limit leaks in `TARGET.md` or `COUNTEREXAMPLE.md`.

## Mathematical & Proof Audit (`COUNTEREXAMPLE.md`)

- **Step 1 (dyadic identities & convergence):** $|I_k| = r^{s(k)}$, $t_k = \sum_{j=0}^k |I_j|$ ($I_0=[0,1], I_1=[1,1+r], I_2=[1+r,1+2r], I_3=[1+2r,1+2r+r^2]$), $\sum_{k=0}^{2^\ell-1}|I_k| = (1+r)^\ell$, $\sum_{k=2^\ell}^{2^{\ell+1}-1}|I_k| = r(1+r)^\ell$, and strict bound $t_k > (1+r)^\ell$ for all $k \ge 2^\ell$ (since $|I_{2^\ell}| = r > 0$) all verified exact; absolute convergence for every $x > 0, r > 0$ follows from $xr(1+r)^\ell e^{-x(1+r)^\ell}$ being summable. Exact.
- **Step 2 (exponential bounds):** (1) $j! \ge 24 \cdot 5^{j-4}$ for $j \ge 4$ (strict for $j \ge 6$), giving $e < 8/3 + 5/96 = 261/96 = 87/32 < 88/32 = 11/4$, so $e^{-1} > 4/11$. (2) $e > 2 \implies e^{-y} < 2^{-y}$ for $y > 0$. (3) $e^{-t} \ge 1 - t$ for all $t \in \mathbb{R}$, giving $e^{-1/1000} \ge 999/1000$. Exact.
- **Step 3 (lower bound at $x_2 = 1/1000$, $r = 1000$):** Keeping only $k = 1$ ($|I_1|=1000, t_1=1001$) gives $F(1/1000) > e^{-1} e^{-1/1000} > \frac{4}{11}\cdot\frac{999}{1000} = \frac{3996}{11000} > \frac{1}{3}$ ($3 \cdot 3996 = 11988 > 11000$). Exact.
- **Step 4 (upper bound at $x_1 = 1/20000$):**
  - $S_0$ ($k \in \{0,1,2\}$): $(1 + 1000 + 1000)/20000 = 2001/20000$ (strict upper bound since $e^{-x_1 t_k} < 1$). Exact.
  - $S_1$ ($k = 3$): $|I_3|=10^6$, $t_3=1002001 > 50 \cdot 20000 \implies x_1 t_3 > 50 \implies S_1 < 50/2^{50} < 1/20000$ ($10^6 < 1048576 = 2^{20} < 2^{50}$). Exact.
  - $\sum_{\ell=2}^\infty T_\ell$: Induction $1001^\ell \ge 500000\ell$ ($\ell \ge 2$) verified (base $1002001 \ge 10^6$; step $1001 > 2$ and $2\ell \ge \ell+1$). Gives $x_1 t_k > 25\ell$, $e^{-x_1 t_k} < 2^{-25\ell}$, $T_\ell < \frac{1000 \cdot 1001^\ell}{20000} 2^{-25\ell} < \frac{1}{20} 2^{-15\ell}$, and sum $< \frac{1}{20}\frac{2^{-30}}{1-2^{-15}} < \frac{1}{20} 2^{-29} < \frac{1}{20000}$. Exact.
  - Total: $F(1/20000) < 2003/20000 < 1/9$ ($9 \cdot 2003 = 18027 < 20000$). Exact.
- **Step 5 (conclusion):** $0 < 1/20000 < 1/1000$ and $F(1/20000) < 1/9 < 1/3 < F(1/1000)$, refuting decreasing/nonincreasing $F(x)$ and showing $F(p^x)$ is not a CDF ($u_1 = \log_p(x_2) < \log_p(x_1) = u_2 \implies F(p^{u_1}) > F(p^{u_2})$). Exact.

## Clean-Room & `verify.py` Audit

- **Independent clean-room script** (`scratch/check_janson97.py`, written before reading `verify.py`, pure integer/Taylor-remainder arithmetic, exit `0`):
  `JANSON97_CLEANROOM_OK` — independently verified Taylor brackets for $2 < e < 11/4$, $e^{1/1000} < 1000/999$, $j! \ge 24 \cdot 5^{j-4}$ ($j=4..20$), exact $I_k$ and $t_k$ for $k=0..127$, all Step 4/5 rational inequalities, and cross-multiplication `2003/20000 < 1/9 < 1/3 < 3996/11000`.
- **External strict AST audit** on `targets/janson-szpankowski-ejc1302-fx-not-decreasing/verify.py` (205 lines, read in full):
  ```
  EXT_AST_HITS: [('Import', 12, ['ast']), ('Import', 13, ['sys']), ('ImportFrom', 14, 'pathlib', ['Path'])]
  ```
  Spotless zero-float pure integer arithmetic (zero `/`, `//`, `%`, `**`, `divmod`, `pow`, `round`, `AugAssign`; uses `>> 1` and `& 1` in `popcount`).
- **Finder's verifier** (`.venv/bin/python -B -W error -u targets/janson-szpankowski-ejc1302-fx-not-decreasing/verify.py`, exit `0`, `0` `__pycache__`/`*.pyc`):
  ```
  AST_SELF_AUDIT=PASS
  STEP1_DYADIC_IDENTITIES=PASS (ell=0..9, k=0..1023)
  STEP2_EXP_BOUNDS=PASS
  STEP3_LOWER_BOUND=PASS (F(1/1000) > 3996/11000 > 1/3; 11988 > 11000)
  STEP4_UPPER_BOUND=PASS (F(1/20000) < 2003/20000 < 1/9; 18027 < 20000)
  STEP5_CONCLUSION=PASS (F(1/20000) < 2003/20000 < 1/9 < 1/3 < 3996/11000 < F(1/1000))
  ALL_CHECKS_PASS
  ```

## Gate 2 Notes (for `watch-4`, already assigned)

- Check `zbMATH Open API` (`Zbl 0884.05004`, `1005.60023` Knessl 2001, `1233.68175` Louchard–Prodinger 2009, `1430.68443` Louchard 2016) and OA preprint mirrors for Knessl / Louchard–Prodinger / Louchard, plus quoted Zenodo queries; do **not** call `OpenAlex` (cooldown until `~2026-12-26T04:40Z`).
