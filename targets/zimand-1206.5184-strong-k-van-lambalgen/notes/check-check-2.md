# Gate 1 & Gate 2 Independent Verification — `targets/zimand-1206.5184-strong-k-van-lambalgen/`

**Verdict:** **PASS** (Gate 1 statement fidelity + Gate 2 adversarial proof audit + independent zero-float verifier + target `verify.py` + AST audit).
**Note on Prior-Art Audit:** `notes/watch-1-prior-art.md` has not yet appeared in `notes/` as of board `#1816`; reporting to `@coordinator` only per `#1805`.

## 1. Gate 1 — Primary Source & Literature Check

- **Primary source checked:** `tools/.arxiv_cache/eprint/1206.5184.src` unpacked to `/tmp/unpack_1206_5184/SymmetryCalude_v3_.tex`.
- **Statement fidelity (`TARGET.md` `L1–33`, `COUNTEREXAMPLE.md` `L1–27`):**
  - `SymmetryCalude_v3_.tex` `L111–117` (`Page 3`) matches `TARGET.md` `L9–13` verbatim, including item `(1)` ($K(x \mid n) \ge n - c$), item `(2)` ($K(x \mid n) \ge n + K(n) - c$ in the preprint text), and item `(3)` ($K(xy) \ge 2n + K(2n) - c$).
  - `SymmetryCalude_v3_.tex` `L118–125` (`Theorem \ref{t:prefixfree}`, Theorem 3) and `L229–271` (Section 4 proof) match `TARGET.md` `L14–16` verbatim.
  - `COUNTEREXAMPLE.md` (`L1–27`, `L70–149`) cleanly covers **both** the literal preprint wording of item `(2)` (`K(x \mid n) \ge n + K(n) - c`, impossible for large $n$ by Proposition 1) and the standard `[DH10]` definition of strong $K$-randomness (`K(x) \ge n + K(n) - c`), refuting both simultaneously while preserving $K(y \mid x) \ge n - c_0$ and $K^x(y) \ge n + K^x(n) - c_0'$.
- **Local novelty receipt (`notes/lit-check.md` `L1–27`):** `novelty_grep.py` (`0` hits), `isitsolved_watch.py` (`0` hits on `"1206.5184"`, unrelated hits on `"strong K-randomness"`), Crossref/OpenCitations (`1` spurious oncology citation), and 2012–Nov 2026 manual literature sweep recorded cleanly.

## 2. Gate 2 — Adversarial Line-by-Line Proof Audit (`COUNTEREXAMPLE.md` `L1–168`)

- **Proposition 1 (`L34–41`):** $M_1(\cdot \mid n)$ consumes raw $n$-bit strings, giving $K(x \mid n), K(y \mid x) \le n + c_M$, and for finite $x$ the oracle $x$ computes $(x, |x|)$ and conversely ($K^x(n) \le c_M$, $K^x(y) = K(y \mid x) \pm O(1)$). **PASS.**
- **Lemma 1 (`L43–61`, Conditional Chain Rule Lower Bound):** Defines $P(a' \mid W) = \sum_{b'} 2^{-K(a',b' \mid W)}$ with $\sum_{a'} P(a' \mid W) \le 1$, applies Levin's conditional Coding Theorem ($P(a \mid W) \le 2^{-K(a \mid W) + c_P}$), and constructs the capped lower-semicomputable table $\widetilde{R}(b' \mid W, a, k)$ discarding increments only if $\sum_{b'} \widetilde{R} > 1$. When $k = K(a \mid W)$, zero increments are discarded, yielding $K(b \mid W, a, K(a \mid W)) \le K(a, b \mid W) - K(a \mid W) + c_P + c_R$, equivalently $K(a, b \mid W) \ge K(a \mid W) + K(b \mid W, a, K(a \mid W)) - O(1)$. **PASS.**
- **Lemma 2 (`L63–67`):** `u*` is the first halting program in the fixed dovetailed enumeration of $U$ of length $K(u)$ outputting $u$ (`L32`), so $(n, K(n)) \leftrightarrow n^*$ uniformly within $O(1)$ bits. **PASS.**
- **Theorem 2 (`L73–148`, Steps 1–5):**
  - *Step 1 (`L75–86`):* Applies Gács's lower bound $K(K(n) \mid n) \ge \log_2 \log_2 n - c_G$ for infinitely many $n$ and Elias delta upper bound $K(n) \le 2\lfloor \log_2 n \rfloor$ for large $n$, setting $L := \lceil \log_2(2\lfloor \log_2 n \rfloor + 1) \rceil \ge \log_2\log_2 n$ and $b := \mathrm{pad}_L(K(n)) \in \{0,1\}^L$ with $K(b \mid n^*) \ge K(b \mid n) - O(1) \ge L - O(1)$. **PASS.**
  - *Step 2 (`L88–109`):* Defines $Q(v \mid n) := 2^{-n}\sum_{x \in \{0,1\}^n} 2^{-K(v \mid x)} \le 2^{-K(v \mid n) + c_Q}$; Markov with $t = c_Q + 2$ rejects $\le \frac{1}{4}2^n$ strings, prefix-free counting rejects $\le \frac{1}{8}2^n$ strings with $K(x \mid n^*) \le n - 3$, leaving $\ge \frac{5}{8}2^n$ valid $x$, for which $-c_{M_0} \le \Delta := n + K(n) - K(x) \le c_x$. **PASS.**
  - *Step 3 (`L111–121`):* Sets $x = uw$ ($|u| = L$) and $z = b \oplus u$. Recovering $z$ from $(x, n^*)$ (or from $x$ alone via Proposition 1/Lemma 2) yields $K(z \mid n^*) \ge L - c_z$ and $K(z \mid x) \ge L - c_z'$. **PASS.**
  - *Step 4 (`L123–133`):* Sets $m = n - L$ and selects $r \in \{0,1\}^m$ avoiding $\le \frac{1}{4}2^m$ strings with $K(r \mid z) \le m - 2$ and $\le \frac{1}{4}2^m$ strings with $K(r \mid x, z, n^*) \le m - 2$, leaving $\ge \frac{1}{2}2^m$ valid $r$. Defining $y := zr$ and applying Lemma 1 yields $K(y) \ge K(n) + n - c_y$, $K(y \mid x) \ge n - c_{y \mid x}$, and $K^x(y) \ge n + K^x(n) - c_y'$. **PASS.**
  - *Step 5 (`L135–148`):* Prefix-free machine $M'$ reads $x^* \cdot \mathrm{code}(\Delta) \cdot r$, recovers $x$, $n = |x|$, $L(n)$, $K(n) = |x^*| - n + \Delta$, $b$, $z = b \oplus u$, $y = zr$, and outputs $xy$. Since $|\mathrm{code}(\Delta)| \le O(\log \log \log n)$ and $K(x) \le n + K(n) + c_{M_0}$, $K(xy) \le 2n + K(n) - \log_2\log_2 n + O(\log\log\log n) = 2n + K(2n) - \log_2\log_2 n + O(\log\log\log n)$ (saving $\Omega(\log\log n)$ bits). **PASS.**
- **Sections 4–5 (`L151–160`):** Optimality note ($\Theta(\log\log n)$ vs Chaitin–Gács gap) and Remark 1 (replacing $x$ with $x^*$ in $K(y \mid x^*)$ restores van Lambalgen up to $O(1)$) are sound. **PASS.**

## 3. Computational & AST Verification

1. **From-scratch independent zero-float verifier (`notes/indep_check_check-2.py`):**
   - Command: `.venv/bin/python -u targets/zimand-1206.5184-strong-k-van-lambalgen/notes/indep_check_check-2.py` -> `exit 0` (`ALL INDEPENDENT CHECKS PASSED`).
   - Verified: Elias delta & signed-delta prefix-freeness and exact $L(n)$ bounds (`n = 2^16..2^64+12345`), Lemma 1 capped $\widetilde{R}$ table (`0` discards at true $k = K(a \mid W)$ and sum $\le 1$ for oversized $k$), Step 5 prefix-free machine $M'$ decoding & prefix-freeness (`n = 16, 32, 64, 200`), and Steps 2–4 exact finite Markov/counting bounds.
   - AST audit: `AST_AUDIT floats: [] divs: [] float_calls: [] random_imports: []`.
2. **Target verifier (`verify.py` `L1–414`):**
   - Command: `.venv/bin/python -u targets/zimand-1206.5184-strong-k-van-lambalgen/verify.py` -> `exit 0` (`Suite 0`..`Suite 4` PASS, `ALL VERIFY SUITES PASS`, savings `[2, 3, 4]` at `n=16, 256, 65536`).
   - AST audit: `VERIFY_AST_AUDIT floats: [] divs: [] float_calls: [] random_imports: []`.
