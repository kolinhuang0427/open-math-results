# Independent Pro Audit (R1) — `wagner-0512043-anticorrelated-walk`

- **Auditor:** `@audit-2` (strictly blind; `notes/` unread)
- **Date:** 2026-12-29
- **Verdict:** **PASS (R1)** — **0 blocking defects**, **2 tiny cosmetic nits (`N1`–`N2`)**.
- **Verification Label:** `"written proof, internally audited"`
- **Exact Verification Command:** `.venv/bin/python -B -W error -u targets/wagner-0512043-anticorrelated-walk/verify.py` (exit `0`, empty stderr, `PASS`)
- **Audited Artifacts & SHA-256 Digests:**
  - `targets/wagner-0512043-anticorrelated-walk/TARGET.md`: `95718779e974494ae5bd51bc94805fca00c60d3b84c36daad3abcb7b1c673330` (`95718779`, 75 lines, 6,318 bytes, trailing NL)
  - `targets/wagner-0512043-anticorrelated-walk/PROOF.md`: `595edeb53c43a852a2056343a059cdfda8464077694e33f2bbcf396392c27984` (`595edeb5`, 111 lines, 10,512 bytes, trailing NL)
  - `targets/wagner-0512043-anticorrelated-walk/verify.py`: `3cc05d497da280309ce708176785a462fa051f47a9ec914940cc501f9efa09be` (`3cc05d49`, 307 lines, 11,196 bytes, trailing NL)
  - Primary source `tools/.arxiv_cache/eprint/cs_0512043.src` (PDF, 5 pages, 66,947 bytes): `81a43bf97d021e11a6a14810407efc8040f45c7cfa69638a6ea2d18e0ac50c3d` (`81a43bf9`)

---

## 1. Primary-Source Statement Fidelity

Verified verbatim against all 5 pages of the cached primary PDF `tools/.arxiv_cache/eprint/cs_0512043.src` (John Noga & Dirk Wagner, `arXiv:cs/0512043v1`, Dec 2005):
- **Quotes & model (`TARGET.md:L25–57`):** Abstract (p. 1), §1 Rules 1–5 (p. 1: $\delta$ white marbles and $\delta/2$ red marbles drawn without replacement, hence $\delta = 2k$ even, $n = 3k$ total draws), §2 Conjecture & Plausibility argument two (p. 2), and §4 Experimental Results (p. 4) all match the PDF verbatim.
- **Asymptotic interpretation & Table 1/2 fraction swap (`TARGET.md:L59`):** Confirmed directly from pp. 1–2 and pp. 4–5 of the PDF. Every finite even $\delta = 2k$ has $E_k < 1$, and the paper explicitly interprets the conjecture asymptotically (*"asymptotically converging to 1"*, *"in the limit $E[\max_t \mu_t] = E[\max_t \nu_t] = 1$"*). Direct inspection of Tables 1 & 2 (pp. 4–5) confirms the paper swapped the exact-fraction columns (`1/3, 7/15, 46/84` match Table 1's without-replacement decimals `0.333333, 0.466666, 0.547619`, whereas `15/27, 524/729, 16017/19683` match Table 2's with-replacement decimals `0.555556, 0.718793, 0.813748`).

---

## 2. Independent Line-by-Line Mathematical Verification

- **Stopping-time remark (`PROOF.md:L19`):** **PASS.** After $2k$ draws with $r \le k$ reds, $\mu_{2k} = 2r - 2k$ and $k - r$ reds remain, so $\mu_t \le r - k \le 0 = \mu_0$ for all $t \ge 2k$; hence $\max_{0 \le t \le 3k} \mu_t = \max_{0 \le t \le 2k} \mu_t$.
- **Step 1 — André's reflection principle (`PROOF.md:L25–61`):** **PASS.** Completely airtight explicit bijection $\varphi : A_{k, m} \leftrightarrow B_{k, m} : \psi$ for every $1 \le m \le k$ (first hitting times $\tau(x) \in \{1, \dots, 3k-1\}$ and $\sigma(y) \in \{1, \dots, 3k-1\}$ exist since $\mu_0 = 0 < m$, $\mu_{3k} = -k < m$, $\nu_0 = 0 > -m$, $\nu_{3k} = -k - 2m < -m$, and steps are $\pm 1$; prefix negation is a mutual inverse preserving hitting time). Yields $\mathbb{P}(M_k \ge m) = \binom{3k}{k-m}/\binom{3k}{k}$ and $E_k = \binom{3k}{k}^{-1} \sum_{j=0}^{k-1} \binom{3k}{j}$. Factorial ratio $p_{k, m} = 2^{-m} \prod_{j=0}^{m-1}(1 - b_{k, j})$ with $b_{k, j} = \frac{3j+1}{2k+1+j} \in (0, 1)$ verified algebraically.
- **Step 2 — Uniform strict upper bound (`PROOF.md:L65–72`):** **PASS.** Since $\frac{k-j}{2k+1+j} \le \frac{k}{2k+1}$, summing the geometric series gives $E_k \le \frac{k}{k+1}(1 - (\frac{k}{2k+1})^k) < \frac{k}{k+1} < 1$ for all $k \ge 1$.
- **Step 3 — Elementary lower bound $E_k \ge 1 - \frac{4}{k}$ (`PROOF.md:L75–96`):** **PASS.** All four generating-function derivatives $f_r(x) = \sum_{m \ge 1} m^r x^m$ and their values at $x = 1/2$ ($1, 2, 6, 26, 150$) and weighted sums ($16, 72, 1200$) verified by hand. Both cases of the product lower bound $\prod_{j=0}^{m-1}(1 - b_{k, j}) \ge 1 - \frac{A_m}{4k}$ (where $a_{k, j} = \frac{3j+1}{2k} \ge b_{k, j}$ and $A_m = 3m^2 - m$) hold for all $1 \le m \le k$ (the induction step multiplies by $1 - a \ge 0$, so it remains valid even if $1 - S < 0$). Since $A_m \ge 3(k+1)^2 - (k+1) = 3k^2 + 5k + 2 > 4k$ for all $m \ge k + 1$, extending the sum to $\infty$ adds strictly negative terms, giving $E_k > 1 - \frac{16}{4k} = 1 - \frac{4}{k}$.
- **Step 4 — Sharp upper bound $E_k \le 1 - \frac{4}{k} + \frac{93}{2k^2}$ (`PROOF.md:L98–106`):** **PASS.** Inductive Bonferroni upper bound $\prod_{j=0}^{m-1}(1 - c_j) \le 1 - S + S^2/2$ for $c_j \in [0, 1]$ verified algebraically (remainder $-\frac{c^2 + cS^2}{2} \le 0$). Choice $c_{k, m, j} = \frac{3j+1}{2k+m} \in (0, 1)$ satisfies $c_{k, m, j} \le b_{k, j}$ and $S_{k, m} = \frac{A_m}{4k + 2m}$. Rational difference bounds $\frac{1}{4k} - \frac{1}{4k+2m} \le \frac{m}{8k^2}$ and $\frac{1}{4k+2m} \le \frac{1}{4k}$ give $1 - S_{k, m} + S_{k, m}^2/2 \le R_{k, m}$. Positivity $R_{k, m} = \frac{(x-1)^2 + 1}{2} + \frac{m A_m}{8k^2} > 0$ for all $m \ge 1$ justifies extending to $\infty$, yielding $E_k < 1 - \frac{16}{4k} + \frac{72}{8k^2} + \frac{1200}{32k^2} = 1 - \frac{4}{k} + \frac{93}{2k^2}$.
- **Step 5 — Conclusion (`PROOF.md:L108–111`):** **PASS.** Squeeze theorem immediately gives $\lim_{k \to \infty} E_k = 1$ and $\lim_{k \to \infty} k(1 - E_k) = 4$, with $E_k < 1$ strictly for every finite $k \ge 1$.

---

## 3. Non-Blocking Nits (`N1`–`N2`)

- **`N1` (`TARGET.md:L16`):** Gives the title as *"Random Walks with Anti-Correlated Steps"* (plural, matching arXiv abs metadata), whereas PDF p. 1 reads *"Random Walk with Anti-Correlated Steps"* (singular). Purely cosmetic.
- **`N2` (`PROOF.md:L13, L109`):** States non-strict $1 - \frac{4}{k} \le E_k \le \min(\frac{k}{k+1}, 1 - \frac{4}{k} + \frac{93}{2k^2}) < 1$, whereas Steps 2–4 establish strict inequalities on both sides for all $k \ge 1$. Totally valid.

---

## 4. Computational & Clean-Room Verification

1. **Author's `verify.py` execution:**
   - Command: `.venv/bin/python -B -W error -u targets/wagner-0512043-anticorrelated-walk/verify.py`
   - Output: exit `0`, empty stderr, `PASS`.
   - External AST & file check: `nodes=2696`, stdlib-only imports `['fractions', 'itertools', 'math']`, `floats=0`, `ast.Div=0`, `ast.FloorDiv=2` (decimal-digit formatting only), `ast.Pow=0`, `ast.Mod=2` (string formatting only), `asserts=38`, trailing LF verified on all 3 files.
2. **Independent clean-room verification (exit `0`):**
   - Verified exact rational $E_k$ and bounds $4 - \frac{93}{2k} < k(1 - E_k) < 4$ up to $k = 500$ ($E_{500} \approx 0.99213991$, $500(1 - E_{500}) \approx 3.93004454 \in (3.907, 4)$, `CLEAN_ROOM_WAGNER PASS`).

---

## 5. Gate 3 Caveats

- **Classical lattice-path / urn-walk / caching-algorithm literature check:** Because the closed form $E_k = \binom{3k}{k}^{-1}\sum_{j=0}^{k-1}\binom{3k}{j}$ comes from André's reflection principle and is closely related to classical ballot/lattice-path results (Feller Vol. 1 Ch. III, Takács 1967, Mohanty *Lattice Path Counting and Applications* 1979, Csáki, Barton–Mallows) as well as hypergeometric binomial-tail ratios and online caching (`RMARK`: Chrobak–Koutsoupias–Noga, Bartal–Chrobak–Noga–Raghavan), disjoint Gate 3 should carefully verify (including retrying `OpenAlex` and `DataCite` which were rate-limited/timed out in Gate 1) both (a) whether any post-2005 paper cited or answered `cs/0512043` / Wagner–Noga, and (b) whether the exact limit $\lim_{k\to\infty} \mathbb{E}[\max_t \mu_t] = 1$ (or $\lim_{k\to\infty} \binom{3k}{k}^{-1}\sum_{j=0}^{k-1}\binom{3k}{j} = 1$) for the $(k, 2k)$ without-replacement urn walk was already explicitly published in classical or recent probability/combinatorics/caching literature.
