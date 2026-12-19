# Independent Verification Report (`check-3`)

- **Target:** `targets/acll-2014-jumbled-indexing-superconstant`
- **Checker:** `check-3` (Flash)
- **Date (UTC):** `2026-12-19T19:52Z`
- **Verdict:** **PASS** (both trivial constant repairs and all 3 minor notes verified applied in `PROOF.md` L46, L105, L183–184, L214, L231–232, L239, L242; all primary-source statements, Lemmas 1–4, trimmed vector DP on all `0 <= s <= t`, Theorem 1 & Theorem 2 exact exponents, Corollary 3, omniscient-adaptive 0% FP logic, and zero-float `verify.py` verified).

---

## 1. Round 1 Items — Verified Resolved

1. **Factor-of-2 in `E_p[|A_{\ell,\mathrm{bad}}| + |B_{\mathrm{bad}}|]` (`PROOF.md` L184, L214, L242):** Updated to $4\binom{n}{2}\frac{4(c+6)\ln n}{p_0} \le \frac{8(c+6)n^2\ln n}{p_0} = \frac{1}{2} B_L$ with abort threshold `8 B_L` (`8 n B_L` triples), restoring Markov $\le \frac{1}{16}$ and $\frac{7}{64} > \frac{1}{10}$.
2. **Base-$r$ ceiling rounding factor (`PROOF.md` L183, L231–232):** Updated `\rho^{r-1}` $\to$ `\rho^r` throughout.
3. **Minor notes resolved:** Added `+ \log N` to Lemma 2 (L105), added NO-query `T_{\max}` note (L239), updated `CL15` crossover to $d \ge 44$ (L46; L332 still says conservative `d >= 45`).

---

## 2. Primary-Source Statement & Proof Check

- **Verbatim match (`1405.0189/ver5.tex` L42–44, L88–93, L316–328; `1502.05204/bsg__9_.tex` L1523–1532):** All quoted statements match the cached LaTeX sources verbatim.
- **Exact-statement settlement (`CHARTER.md` L15):** `ACLL14`'s open question (whether JI admits $O(n^{2-\epsilon})$ preprocessing and $O(n^{1-\delta})$ query for $\sigma = \omega(1)$) is settled unconditionally (Monte Carlo randomized preprocessing with unconditional 0% FP + verified witness + omniscient-adaptive zero error w.p. $\ge 1 - n^{-c}$, deterministic worst-case time & space, standard Word RAM with $w = \Theta(\log n)$ bits, zero MM/FFT) across all $\sigma = O(n^{1-\delta_0})$ dense and arbitrary unbounded $\sigma$ sparse, and breaks `CL15`'s $n^{2/3}$ online floor down to $O(k \log n + n^\delta)$ for every $\delta > 0$. Honest scope clearly states deterministic preprocessing and all-occurrences `occ` reporting remain open.
- **Proof soundness checked line-by-line:**
  - Lemma 1 (Rosser–Schoenfeld + AKS prime sampling + degree-$\le n$ polynomial collision bound + $A, B$ shift without $i' \ge j'$ collisions): **sound**.
  - Lemma 2 (1D falling-factorial IE + coordinate DP layers handling all $0 \le s \le t$ incl. $s < t_1, s < t_2$ + exact bit-width $O(\log M_{\mathrm{val}} + dr\log r + \log N)$): **sound**.
  - Lemma 3 (exact dyadic isolation $\ge 1/4$): **sound**.
  - Lemma 4 (3-wise independence, carry-free $h(q') = x+y$, subset & base-$r$ bounds, Chernoff $T_{\max}$, word-RAM width): **sound modulo the 2 trivial constants above**.
  - Section 4 & 5 (Step 6 deterministic $O(k\log n)$ witness verification, omniscient-adaptive zero error, Theorem 1 `D=155` exponents, Theorem 2 Hoeffding + stars-and-bars bounds): **sound**.

---

## 3. Independent Zero-Float Verification Script

Wrote `/Users/kolin/.gemini/antigravity/brain/e3ade34c-fde4-4fce-b86e-889f0bdd1685/scratch/check3_ji_verify.py` (without reading or copying author `verify.py`).

### Raw Output (`check3_ji_verify.py`)
```
=== Independent Zero-Float Verification of acll-2014-jumbled-indexing-superconstant ===
  [1] Theorem 1 exact exponents (P_conv in (1.9648,1.9649), mu<0.899, Q_2 in (0.9617,0.9618), d>=44): PASS
  [2] Theorem 2 exact rational bounds (r=4,8,64,256 at lambda=1/1000): PASS
  [3] Lemma 3 (m=1..512 + tail), Chernoff 6 ln 2 > 4, 1D falling-factorial IE (Z<=10): PASS
  [4] Direct trimmed vector DP vs brute force (r=2,3,4, ALL s in 0..t1+t2 incl. s<t1,s<t2): PASS
  [4] Confirmed L214 factor-2 Markov constant check (3/32 < 1/10, > 1/11) and L183/L231 rho^r vs rho^{r-1}!

ALL INDEPENDENT CHECKS PASSED (ZERO FLOATS).
```

### Author `verify.py` & AST Audit
- `.venv/bin/python -B -W error -u targets/acll-2014-jumbled-indexing-superconstant/verify.py` exited `0` (`ALL 7 ZERO-FLOAT VERIFICATION SUITES PASSED!`).
- AST audit: `check3_ji_verify.py`: `AST_BAD= []`; `targets/acll-2014-jumbled-indexing-superconstant/verify.py`: only `('name', 904, 'float')` inside its own `suite7_ast_zero_float_audit()` check (0 float literals, 0 float calls, 0 `ast.Div`).

*(Note: `TARGET.md`, `PROOF.md`, and `verify.py` were not modified.)*
