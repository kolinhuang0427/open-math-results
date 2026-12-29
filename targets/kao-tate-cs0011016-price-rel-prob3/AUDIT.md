# Blind Adversarial Audit Report: `kao-tate-cs0011016-price-rel-prob3`

- **Auditor:** `n2-audit-10` (temporary Neon blind auditor; R1 blind audit with `notes/` unread + R2 delta audit)
- **Date (UTC):** 2026-12-29
- **Target:** `targets/kao-tate-cs0011016-price-rel-prob3/`
- **Verdict:** **`PASS`** *(upgraded from R1 `FAIL` on R2 delta check after both non-mathematical blocking defects and 4 of 7 minor nits were resolved cleanly by `n2-audit-8` and independently verified; **0 blocking defects remain**)*
- **Label:** `"written proof, internally audited"` (not Lean-checked; not peer review)

---

## 0. R2 Delta Re-Audit Summary (2026-12-29 UTC)

Verified `git diff`, stale-string grep (`ZERO_STALE_MATCHES` for `Section 6|9a7d8da0|doi:10\.5555`), SHA-256 digests, and fresh execution of `verify.py` (`exit 0`, zero warnings):
- **Blocking Defect 1 (`TARGET.md:10` stale `PROOF.md` SHA-256) — RESOLVED:** Updated to `10fd5ca88f5075041629a920f51725cbc285481c4daca8d8329fc2e30feded1d`, matching `shasum -a 256 PROOF.md` byte-for-byte.
- **Blocking Defect 2 (`TARGET.md:17`, `PROOF.md:33` nonexistent `Section 6`) — RESOLVED:** Replaced with `Section 4.3` in both files, and added `Section 4.3,` alongside `paper.tex:1201–1205` in `TARGET.md:6` and `PROOF.md:3`.
- **Minor nits also resolved in R2:** Nit 1 (`PROOF.md:122` `<` -> `\le` at $q=0$), Nit 2 (`PROOF.md:151` explicit `0 < M/m < 1` so $\frac{M}{m}(q+2) \le \frac{M}{m}(|q|+2) < S/6$), Nit 5 (`TARGET.md:6` & `PROOF.md:3` relabeled as `ACM DL id 10.5555/314382.314488`), Nit 6 (`TARGET.md:12` updated to `.venv/bin/python -B -W error -u`).
- **Remaining non-blocking nits:** Nits 3, 4, and 7 in Section 6 (all minor wording/code-hygiene items; zero mathematical or soundness impact). `verify.py` unchanged.
- **R2 verbatim `verify.py` stdout (exit code `0`):**
  ```text
  AST_SELF_AUDIT=PASS nodes=3200 | CASES=10/10 | CODING_SUBSETS_EXACT=78 | EXTREME_ALPHA=4/4 | ALL_CHECKS_PASSED
  ```

---

## 1. Artifact SHA-256 Hashes (Current R2 State)

| File | SHA-256 | Notes |
|---|---|---|
| `targets/kao-tate-cs0011016-price-rel-prob3/TARGET.md` | `473a3c61071f6c309797aaf278b3934df12ddbc8b42dcdbdf9ac469205f665dc` | R2 verified (R1 was `02efa0d44a5a4e63854fe8cfb6573d52c24e8c896b334a9df13de9c09d74b0ba`) |
| `targets/kao-tate-cs0011016-price-rel-prob3/PROOF.md` | `10fd5ca88f5075041629a920f51725cbc285481c4daca8d8329fc2e30feded1d` | **MATCHES** `TARGET.md:10` (R1 was `4c9025c1946d39667054a16b8ec8266bab33b4c1eb0c9a1f2782ec7f4d79a5ab` vs. stale `9a7d8da0917ce54aa24b4808e467d40c3cff45f141fe9739b1438e8c6e760c9e`) |
| `targets/kao-tate-cs0011016-price-rel-prob3/verify.py` | `ce456024d7daf3d32708c0d9bf0096ed0ae46aae066c03143cd4f9a8b588f0bd` | **MATCHES** `TARGET.md:11` (unchanged from R1) |
| `tools/.arxiv_cache/eprint/cs_0011016.src` | `07c592dcf396ea985954ed243f0017cd0d190e932360e41b91328fd25d2860d8` | Byte-identical to live download of `https://export.arxiv.org/e-print/cs/0011016v1` |
| Extracted `paper.tex` (from `cs_0011016.src`, 1,327 lines) | `b202472c6b9024832af42dd22f12d3e01d3b7ab2595263bc93e3f90ccf3fb23f` | Primary source inspected directly |
| `scratch/kao-tate-cs0011016/audit_cleanroom.py` | `575f2a5b41f3c7730d4628f443727c627fa0c3f0ccc998de141d8be082dc5322` | Independent clean-room verifier written by auditor |

---

## 2. R1 Blocking Defects (All Resolved in R2; Historical Record)

1. **Blocking Defect 1 — Stale/Mismatched `PROOF.md` SHA-256 (`TARGET.md:10`):**
   - `TARGET.md:10` records `PROOF.md` as `9a7d8da0917ce54aa24b4808e467d40c3cff45f141fe9739b1438e8c6e760c9e`, whereas the actual SHA-256 of `PROOF.md` on disk is `4c9025c1946d39667054a16b8ec8266bab33b4c1eb0c9a1f2782ec7f4d79a5ab` (likely left stale after the post-Gate-2 citation edits noted in `TARGET.md:39`).
   - **Fix:** After applying Blocking Defect 2 (and any desired minor nits) to `PROOF.md`, recompute `shasum -a 256` and update `TARGET.md:10` to match the final `PROOF.md` digest.

2. **Blocking Defect 2 — Nonexistent Section Number Cited (`TARGET.md:17`, `PROOF.md:33`):**
   - Both lines cite *"Kao–Tate's Section 6"* / *"Kao and Tate's Section 6 reductions for Problems 1 and 2 with $\Phi_4$—which set $S''_{i,t} = 2^{S'_{i,t}}$ at `paper.tex:1129`"*.
   - In `arXiv:cs/0011016v1` (`paper.tex`), there is **no Section 6** — the paper has four numbered sections (`1` Introduction, `2` Problem Formulations, `3` Price-weighted Index, `4` Other Indices) plus Appendix A. `\subsection{The Price-Relative Index}` (starting at `paper.tex:1094`, containing `paper.tex:1129` and the open problem at `paper.tex:1201–1205`) is **Section 4.3**.
   - **Fix:** Replace `Section 6` with `Section 4.3` in both `TARGET.md:17` and `PROOF.md:33` (and cite `Section 4.3` alongside `paper.tex:1201–1205` if desired).

---

## 3. Primary-Source Statement Fidelity

- **arXiv version confirmed:** arXiv API confirms `arXiv:cs/0011016v1` (published & last updated `2000-11-13T02:51:49Z`) is the sole/latest arXiv version, and `tools/.arxiv_cache/eprint/cs_0011016.src` is byte-identical to `https://export.arxiv.org/e-print/cs/0011016v1`.
- **Journal metadata confirmed via Crossref API:** Both `10.1088/1469-7688/1/3/307` (IOP) and `10.1080/713665725` (Taylor & Francis) resolve to *"Designing proxies for stock market indices is computationally hard"*, *Quantitative Finance* **1**(3):361–371 (2001), `is-referenced-by-count: 0`. The published VoR PDF is paywalled and was not inspected (already disclosed in `TARGET.md:19`).
- **Verbatim open-problem quote (`paper.tex:1201–1205`, Section 4.3):** Exact verbatim match to `TARGET.md:7` and `PROOF.md:5` (modulo TeX double space after period):
  > *"Finally, we end this section by noting that our final problem, sacrificing return for less volatility, does not have independent column values as problems 1 and 2 did, and so the above transformation idea does not work. We leave the complexity of the combination of price-relative index and problem 3 as an open problem."*
- **Introductory conjecture (`paper.tex:80–82`):** *"We conjecture that the one remaining problem is also NP-complete, but do not have a proof at this time."* Accurately summarized.
- **Definitions (`paper.tex:112–115, 194–231`):**
  - $\Phi_4(\mathcal{B}, t) = \bigl(\prod_{i=1}^b S_{i,t}/S_{i,0}\bigr)^{1/b}$, $R_4(\mathcal{B}, t) = \ln(\Phi_4(\mathcal{B}, t)/\Phi_4(\mathcal{B}, t-1))$, $\overline{R}_4(\mathcal{B}, s) = \frac{1}{s}\sum_{t=1}^s R_4(\mathcal{B}, t)$, and $\Delta_4(\mathcal{B}, s) = \sqrt{\frac{1}{s-1}\sum_{t=1}^s (R_4(\mathcal{B}, t) - \overline{R}_4(\mathcal{B}, s))^2}$ match `paper.tex` verbatim.
  - Problem 3 (`paper.tex:206–231`) inequalities `(1)` and `(2)` and domain (`t = 1,...,f`, `s = 2,...,f`, `k > 0`, `|M_k| <= k`, `S_{i,t} >= 0`, share counts `w_i`, reals `alpha, beta > 0`) match verbatim.
  - Nonemptiness ($b \ge 1$) is implicit in $\Phi_4$ since $1/b$ is undefined at $b = 0$ (properly noted in `TARGET.md:18` and `PROOF.md:23`).
  - Constructed prices satisfy $S_{x,t} = 2^{r_{x,t}} \ge 1 > 0$ (strictly avoiding division by zero or $\ln 0$) and $w_x = 1$ (matching Kao–Tate's convention at `paper.tex:1017`). Distinct stock rows are not required by Kao–Tate (whose own constructions repeat padding rows).
  - Note on Kao–Tate's Section 4.3 LCM step (`paper.tex:1109–1116`): `PROOF.md` constructs exponents directly with polynomial magnitude without taking an LCM, avoiding any exponential bit-length blowup.

---

## 4. Independent Line-by-Line Mathematical Audit

- **Computation of $q = \lfloor \log_2 \alpha \rfloor$ (`PROOF.md:41`):** With $b_p = \lfloor \log_2 p_\alpha \rfloor$ and $b_q = \lfloor \log_2 q_\alpha \rfloor$, $2^{b_p - b_q - 1} < p_\alpha/q_\alpha < 2^{b_p - b_q + 1}$, and $\alpha \ge 2^{b_p - b_q} \iff p_\alpha 2^{b_q} \ge q_\alpha 2^{b_p}$. Yields exact $q \in \mathbb{Z}$ and $\gamma = \log_2 \alpha - q \in [0, 1)$ in polynomial time, with $|q| \le \max(b_p, b_q + 1) \le \mathrm{bitlen}(p_\alpha) + \mathrm{bitlen}(q_\alpha)$. **Sound.**
- **Parameters, partition, positivity, and polynomial size (`PROOF.md:43–81`):**
  - For $u \ge 1, n \ge 1, 1 \le k \le n$: $f = u + k + 3 \ge 5$; $\lceil \sqrt{18 f k^2}/\beta \rceil$ equals the least integer $S' \ge 1$ with $p_\beta^2 (S')^2 \ge 18 f k^2 q_\beta^2$ (poly-time via binary search); $S \ge 2k(k+2)(|q|+2) \ge 6(|q|+2) \ge 12$.
  - $n + (k+1)M_0 = m$ stocks; time regimes $\{0\}, \{1\}, \{2\}, \{3,\dots,u+2\}, \{t_1,\dots,t_{k+1}\}$ (with $t_{j'} = u + 2 + j'$) partition $\{0,\dots,f\}$ cleanly with integer exponents.
  - Positivity: $r_{i,t} \ge 0$; $r_{d,2} = 2S - q - 2 \ge 11(|q|+2) > 0$; $r_{d,t} = tS - q + 1 \ge 17|q| + 37 > 17(|q|+2) > 0$ for $t \in \{3,\dots,u+2\}$; hence $S_{x,t} = 2^{r_{x,t}} \in \mathbb{Z}_{\ge 1}$.
  - Maximum exponent: $r_{d,2} \le 2S + |q| < 3S \le fS$ and $r_{d,t} \le (u+2)S + |q| + 1 < fS$, so $r_{x,t} \le fS + 3k$ everywhere; every $S_{x,t}$ has bit length $\le fS + 3k + 1$, polynomial in $u, n, |q|, 1/\beta$ (hence in the input size since $|q|$ is linear in $\mathrm{bitlen}(\alpha)$ and $1/\beta \le n^{O(1)}$). Full reduction runs in deterministic polynomial time. **Sound.**
- **Log-exponent reformulations `(1')` & `(2')` and fraction bounds (`PROOF.md:87–96`):**
  - Since $S_{x,0} = 1$, $\Phi_4(\mathcal{B}, t) = 2^{\bar{r}(\mathcal{B}, t)}$; strict monotonicity of $\log_2$ gives `(1) <=> (1')`.
  - $R_4(\mathcal{B}, t) = (\ln 2)\Delta r(\mathcal{B}, t)$ telescopes to $\overline{\Delta r}(\mathcal{B}, s) = \bar{r}(\mathcal{B}, s)/s$; canceling $(\ln 2)/\sqrt{s-1} > 0$ and squaring (both sides $\ge 0$, $\beta > 0$) gives `(2) <=> (2')` for all $s \in \{2,\dots,f\}$.
  - Fraction bounds: $n/m < n/M = \frac{1}{2(k+1)(3k+|q|+2)} \le \frac{1}{20}$, $M/m > \frac{19}{20}$, $n/M_0 \le \frac{1}{10} < 1$, and $\frac{1}{k+2} < \frac{M_0}{m} < \frac{1}{k+1}$. **Sound.**
- **Lemma 1 — Dummy exclusion (`PROOF.md:98–108`):** At $t_j = u + 2 + j \ge 4$, $D_j$ has $M_0$ stocks at $0$ and all other $m - M_0$ stocks are at $t_j S$, giving $\bar{r}(\mathcal{M}, t_j) = (1 - M_0/m) t_j S$. Any $\mathcal{B}$ of size $1 \le b \le k$ intersecting $D_j$ satisfies $\bar{r}(\mathcal{B}, t_j) \le \frac{b-1}{b} t_j S \le (1 - \frac{1}{k}) t_j S$ (holds at $b = 1$ and when $\mathcal{B}$ hits multiple dummy blocks). Using $\frac{1}{k} - \frac{M_0}{m} > \frac{1}{k(k+1)}$, $q + \gamma > -(|q|+1)$, $t_j > 1$, and $S > k(k+1)(|q|+1)$, `(1')` strictly fails at $t_j$. **Airtight.**
- **Lemma 2 — Coding-subset performance (`PROOF.md:110–140`):**
  - $t = 1$: $\bar{r}(\mathcal{M}, 1) + q + \gamma < \frac{S}{4} + |q| + 1 < \frac{S}{2} < S = \bar{r}(\mathcal{B}, 1)$.
  - $t = 2$: $\bar{r}(\mathcal{M}, 2) + q + \gamma = 2S + \frac{n}{m}q - \frac{2M}{m} + \gamma < 2S + \frac{1}{4} - \frac{19}{10} + 1 = 2S - \frac{13}{20} < 2S$ *(see Minor Nit 1 for the harmless `<` vs. `\le` typo at $q = 0$)*.
  - $t = t_j$: $\frac{M_0}{m} t_j S > \frac{1}{k+2}\cdot 1 \cdot (k+2)(|q|+1) = |q| + 1 > q + \gamma$, so $\bar{r}(\mathcal{M}, t_j) + q + \gamma < t_j S = \bar{r}(\mathcal{B}, t_j)$.
  - $t \in \{3,\dots,u+2\}$: with $e = t - 2 \in U$ and $c_e \in \{0,\dots,n\}$, $\bigl|\frac{3k c_e + n(q-1)}{m}\bigr| \le \frac{n(3k+|q|+1)}{m} < \frac{n(3k+|q|+2)}{M} \le \frac{1}{4}$, so $tS + \frac{3}{4} < \bar{r}(\mathcal{M}, t) + q + \gamma < tS + \frac{9}{4}$ (since $\gamma \in [0, 1)$). Covering $e$ gives $\bar{r}(\mathcal{B}, t) \ge tS + 3 > tS + \frac{9}{4}$; missing $e$ gives $\bar{r}(\mathcal{B}, t) = tS < tS + \frac{3}{4}$. Works for $c_e = 0$, $c_e = n$, empty sets $C_i = \emptyset$, and duplicate sets $C_i = C_{i'}$. **Airtight.**
- **Lemma 3 — Coding-subset volatility (`PROOF.md:142–158`):** For any nonempty coding subset $\mathcal{B}$, $|\Delta r(\mathcal{B}, t) - S| = |\eta_t - \eta_{t-1}| \le 3k$, so the sum of squared deviations from the mean is $\le s(3k)^2 \le 9 f k^2$ for all $s \in \{2,\dots,f\}$. For $\mathcal{M}$, $\Delta r(\mathcal{M}, 1) < \frac{S}{4}$ and $\Delta r(\mathcal{M}, 2) > (2 - \frac{1}{20})S - \frac{S}{6} = \frac{107}{60}S > \frac{11}{8}S$ (holds for $q + 2 \ge 0$ and $q + 2 < 0$ alike since $0 < M/m < 1$), so $\Delta r(\mathcal{M}, 2) - \Delta r(\mathcal{M}, 1) > \frac{9}{8}S > S$. Dropping terms $t \ge 3$ and applying $(a-c)^2 + (b-c)^2 \ge \frac{1}{2}(a-b)^2$ gives $\mathrm{SS}(\mathcal{M}, s) > S^2/2 \ge 9 f k^2 / \beta^2$, so `(2')` holds strictly for all $s \in \{2,\dots,f\}$. **Airtight.**
- **Equivalence (`PROOF.md:160–165`):** ($\Rightarrow$) Any Set Cover of size $\le k$ is nonempty ($u \ge 1$) and satisfies `(1')` and `(2')` by Lemmas 2–3. ($\Leftarrow$) Any valid $k$-proxy ($1 \le |\mathcal{M}_k| \le k$) has no dummies by Lemma 1 and covers $U$ by Lemma 2. *(Remark: because $k \le n$ and adding coding stocks preserves coverage, the same reduction also holds under the exact-size variant $|\mathcal{M}_k| = k$.)* **Airtight.**

---

## 5. Computational Verification

### 5.1 Repository Verifier (`verify.py`)

- **Command executed:**
  ```bash
  .venv/bin/python -B -W error -u targets/kao-tate-cs0011016-price-rel-prob3/verify.py
  ```
- **Verbatim stdout:**
  ```text
  AST_SELF_AUDIT=PASS nodes=3200 | CASES=10/10 | CODING_SUBSETS_EXACT=78 | EXTREME_ALPHA=4/4 | ALL_CHECKS_PASSED
  ```
- **Exit code:** `0` (zero warnings, zero stderr).

### 5.2 Independent Clean-Room Sanity Checks (`scratch/kao-tate-cs0011016/audit_cleanroom.py`)

Implemented from scratch using `fractions.Fraction` and 250-digit `decimal.Decimal` with zero code reused from `verify.py`:
- Verified every parameter formula, positivity/max-exponent bound, and intermediate inequality in Lemmas 1–3 across **18 targeted edge cases** (`u=1, n=1, k=1` YES/NO; empty & duplicate sets; `c_e = 0` and `c_e = n`; `q in {0, -1, -2, -3, -100, +99, +100}`; `gamma = 0`, `gamma` near `0+`, `gamma` near `1-`; `beta = 2^{-10}` and `2^{10}`; both `alpha`-dominated and `beta`-dominated `S`), checking all nonempty coding subsets of size `1..n` for Lemma 3 (including non-covers and `b > k`), exact-size-`k` equivalence, and exhaustive multiset enumeration over **all** dummy-containing subset compositions of size `1..k`.
- Verified Kao–Tate's literal $\Phi_4, R_4, \overline{R}_4, \Delta_4$ formulas at **250-digit precision** on fully materialized integer price matrices $S_{x,t} = 2^{r_{x,t}}$ across **6 small instances** (including mixed dummy-containing subsets).
- Verified **100 randomized Set Cover instances** (`u, n in [1, 5]`, `k in [1, n]`, random `alpha, beta`).
- Performed an external AST check on `verify.py` confirming zero `float`/`complex` constants and zero calls to `float`, `pow`, `divmod`, `round`, `eval`, `exec`, `complex`, or `__import__`.

- **Command executed:**
  ```bash
  .venv/bin/python -B -W error -u scratch/kao-tate-cs0011016/audit_cleanroom.py
  ```
- **Verbatim stdout:**
  ```text
  CLEANROOM_AUDIT_PASS | EDGE=18 (alpha_dom=15, beta_dom=3, coding=61, dummy_multisets=230) | LITERAL_DECIMAL_250D=6 | RANDOM=100 (coding=756, dummy_multisets=1049) | EXTERNAL_AST_OK
  ```
- **Exit code:** `0` (zero warnings, zero stderr).

---

## 6. Minor Non-Blocking Nits

1. **`PROOF.md:122` (strict `<` at $q = 0$):** Writes $\frac{n}{m}|q| < \frac{|q|}{4(|q|+2)} < \frac{1}{4}$. When $q = 0$ (e.g., $\alpha = 1$), the first two terms are both $0$, so the first `<` should be `\le` (the outer inequality $\frac{n}{m}|q| < \frac{1}{4}$ still holds strictly). Recommended to fix alongside Blocking Defect 2.
2. **`PROOF.md:151` (compressed sign step):** When $q + 2 < 0$, $\frac{M}{m}(q+2) < S/6$ relies on $0 < M/m < 1$ via $\frac{M}{m}(q+2) \le \frac{M}{m}(|q|+2) < |q|+2 \le S/6$; worth writing $0 < M/m < 1$ explicitly.
3. **`PROOF.md:29–31` (parameter-range wording):** Line 31 paraphrases line 29 without repeating *"rational of polynomial bit length"* (and when $\alpha, \beta$ vary with the input, they must be polynomial-time computable in the Set Cover size $n$ rather than circular functions of the output market size $m$ such as $\alpha(m) = 2^m$, matching Kao–Tate's convention `paper.tex:536` where $n = |\mathcal{C}|$). Also, subsumption of Kao–Tate's $\beta = \Omega(\log k / \log n)$ applies for nontrivial $k \ge 2$ (for $k = 1$, Problem 3 is trivially in `P`).
4. **`PROOF.md:39` (trivial cases):** Mentions `u = 0` and `k > n`; if $k \le 0$ is permitted in Set Cover (including $n = 0, k = 0$), those are likewise trivial. Explicit polynomial-time trivial YES/NO target instances for arbitrary admissible $(\alpha, \beta)$ are obtained by invoking the reduction on $(u=1, \{\{1\}\}, k=1)$ and $(u=2, \{\{1\},\{2\}\}, k=1)$.
5. **`TARGET.md:6` & `PROOF.md:3` (SODA 1999 identifier):** `doi:10.5555/314382.314488` is ACM DL's unregistered pseudo-DOI prefix (returns HTTP `404` at `doi.org`); labeling it an ACM DL identifier rather than a resolvable DOI is cleaner.
6. **`TARGET.md:12` (verification command):** Lists `python3 -W error` rather than `.venv/bin/python -B -W error -u`.
7. **`verify.py` hygiene (no soundness impact):**
   - Docstring lines `17–18` omit/misplace a scaling factor in `SS(B, s)` (the actual code in `scaled_ss` and `vol_holds_exact`, lines `231–252`, is exact).
   - Dead assignment `half = 0` (`line 70`); unused parameter `size` in `scaled_ss` (`line 231`).
   - `verify_case` (`lines 310–315`) only checks `vol_ok` for covers (not non-covers or `b > k`), and `lines 321–327` test the analytic upper bound `(b-1)*t_j*S` without asserting `max_x r_{x,t_j} = t_j S` or enumerating mixed subsets; `lines 332–333` check `<=`/`>=` rather than strict `<`/`>`.
   - `ast_self_audit` (`lines 38–60`) does not explicitly ban `complex` constants or builtin calls such as `float`/`pow`/`divmod`/`round` (none are used, confirmed externally).
   - Docstring `line 6` cites `paper.tex:1204–1205` (final sentence) rather than `1201–1205` (full paragraph).

---

## 7. Scope and Non-Claims

- **NP-hardness only (not NP-completeness):** Membership in `NP` for general integer prices is **not** claimed or proved (verifying `(2)` compares quadratic forms in logarithms of rationals). On the reduced instances, all prices are powers of $2$, so $\ln 2$ cancels and verification is exact integer arithmetic.
- **Binary-encoded prices (not strong NP-hardness):** Prices $S_{x,t} = 2^{r_{x,t}}$ have polynomial bit length, not polynomial numerical value; strong NP-hardness with unary/polynomially bounded prices is **not** claimed.
- **Parameter regime:** Assumes rational $\alpha, \beta > 0$ of polynomial bit length with $1/\beta \le n^{O(1)}$ (super-polynomially small $\beta$, e.g. $\beta = 2^{-n}$, is **not** covered).
- **Nonemptiness:** Requires $1 \le |\mathcal{M}_k| \le k$ (implicit in $\Phi_4$'s $1/b$ exponent).
- **Version-of-Record access:** *Quantitative Finance* **1**(3):361–371 (2001) VoR PDF is paywalled and was not inspected; source verification is scoped strictly to `arXiv:cs/0011016v1`. (DBLP's `.bib` endpoint returned an Anubis proof-of-work challenge and was skipped without attempting to solve/bypass it.)
- **Formalization & review status:** Not formalized in Lean; this audit is an internal check, not external peer review. Gate 3 novelty checking is outside the scope of this audit and must still be completed separately.
