# Independent Pro Audit Report (R1, Blind) — `lee-1008.2194-signcoh-ce`

- **Auditor:** `audit-1` (Gemini Pro Next / `auto`, strictly blind R1 audit: read only primary source `tools/.arxiv_cache/eprint/1008.2194.src`, `tools/.arxiv_cache/abs/1008.2194.html`, `TARGET.md`, `COUNTEREXAMPLE.md`, and `verify.py`; did **not** read `notes/` or prior board messages)
- **Date (UTC):** `2026-12-29`
- **Primary source:** Kyungyong Lee, *Strong sign-coherency of certain symmetric polynomials, with application to cluster algebras*, `arXiv:1008.2194v1` (`math.CO`, submitted 12 Aug 2010, no `v2`, no `Journal-ref:`, no publisher DOI; `1008.2194.src` decompresses to 1,245 lines / 87,851 bytes of LaTeX)
- **Audited file SHA-256 digests:**
  - `targets/lee-1008.2194-signcoh-ce/TARGET.md`: `1788de598840b68ee56dcb2a582919535ed5a1685f3e27b5fac3e98e27642b8d` (`1788de59`)
  - `targets/lee-1008.2194-signcoh-ce/COUNTEREXAMPLE.md`: `89da72717c2aa0f78cba775b2d7ae3b17ccdff5f32e5731ee5d37fa2c4462517` (`89da7271`)
  - `targets/lee-1008.2194-signcoh-ce/verify.py`: `db4f509950b80a6f8351e6b4fbbd2d63f1ce2a069004b786b22e301af2305b55` (`db4f5099`)
  - `tools/.arxiv_cache/eprint/1008.2194.src` (= `1008.2194v1.src`): `c3862463d2091330e95e039f4da6b9aef852c83d9464dd7c6d8b3ddecba479f1` (`c3862463`)
- **Verdict:** **PASS** — **0 blocking defects**, **1 tiny cosmetic nit (`N1`)**
- **Verification label:** `counterexample, verified by exact computation`
- **Exact verification command:** `.venv/bin/python -B -W error -u targets/lee-1008.2194-signcoh-ce/verify.py`

---

## 1. Primary Source Fidelity & Conventions Check

Decompressed `tools/.arxiv_cache/eprint/1008.2194.src` directly and inspected `tools/.arxiv_cache/abs/1008.2194.html`:

1. **Verbatim definitions & conjecture statement (`L251–258`, `L266–268`, `L272–280`):**
   - Every definition ($\sigma(S_j)$, block order $S_i < S_j \iff \min S_i < \min S_j$, $d(j,i) = |S_j|\sigma(S_i) - |S_i|\sigma(S_j)$, $e(T)$, $e(P)$, and $EC_n(Z; q, t, r)$) and both conjectures (`Conjecture~\ref{symconj}` `L272–274`, `Conjecture~\ref{signcohconj}` `L276–278`) plus the claim on `L280` (*"Conjecure~\ref{symconj} and Conjecure~\ref{signcohconj} are true for $n\leq 7.$"*) match `TARGET.md:L22–41` and `COUNTEREXAMPLE.md:L5` verbatim.
   - `1008.2194.html` confirms `v1` only (`Thu, 12 Aug 2010 19:28:41 UTC`), `Comments: 8 pages, Comments are welcome`, no `Journal-ref:`, and no publisher DOI.
2. **Symmetric-basis conventions verified directly against Lee's source:**
   - Lee's `Example~\ref{ECexample}` (`L295–301`, Schur expansion of $EC_3$) and his embedded Macaulay2 transition formulas after `\end{document}` (`L664–683`, `L1201–1220`) confirm 100% standard Macdonald/Stanley conventions for $m_\lambda$, $s_\lambda = \sum_\mu K_{\lambda,\mu} m_\mu = \det(e_{\lambda'_i - i + j})$, $h_\lambda$, $e_\lambda = \prod_i e_{\lambda_i}$, and $p_\lambda$.
   - *Forensic confirmation of why Lee's `L280` claim erred:* Lee's own Macaulay2 scripts for $n = 6$ and $n = 7$ embedded after `\end{document}` (`L688–1221`) copy-pasted the degree-$\le 5$ monomial-to-Schur/elementary expansion formulas (`L1201–1220`), omitting all degree-$6$ and degree-$7$ partitions where the counterexamples live.
3. **L15 completeness & non-claims:**
   - `Conjecture~\ref{signcohconj}` asserts sign-coherence (single-signed integer polynomial coefficients in $q, t, r$ **and** sign depending only on the parity of $\ell(\lambda)$) for all $n \ge 1$ and all five bases ($m, s, h, e, p$), assuming `Conjecture~\ref{symconj}`.
   - The counterexamples at $n = 6$ (parity violation in Schur basis) and $n = 7$ (internal mixed signs in a single partition coefficient in both Schur and elementary bases, invariant under all sign flips $(q, t, r) \mapsto (\pm q, \pm t, \pm r)$) completely refute `Conjecture~\ref{signcohconj}` (and Lee's `L280` $n \le 7$ claim).
   - Non-claims (`Conjecture~\ref{symconj}`, `Conjecture~\ref{ECecconj}`, and the $m, h, p$ bases) are stated explicitly and honestly in `TARGET.md:L67` and `COUNTEREXAMPLE.md:L65`.

---

## 2. Mathematical Verification of Reduction & Counterexamples

1. **Reduction to $EC_n^{\mathrm{top}}(Z; t, r)$ (`COUNTEREXAMPLE.md` §1):** **Sound.**
   - Each $e(S_j)$ ($m_j = |S_j|$) has $\deg_Z(e(S_j)) \le m_j - 1$ with top-degree component $e^{\mathrm{top}}(S_j)$ obtained by dropping every $-i$.
   - Each block factor $-|S_j|q + t\sigma(S_j) - r\sum_{i<j} d(j,i)$ has $\deg_Z \le 1$ with top-degree component $t\sigma(S_j) - r\sum_{i<j} d(j,i)$.
   - Hence $\deg_Z(EC_n(Z; q, t, r)) \le \sum_j ((m_j - 1) + 1) = n$, and every monomial divisible by $q$ has $Z$-degree $\le n - 1$; thus the homogeneous $Z$-degree-$n$ component of the full polynomial $EC_n(Z; q, t, r)$ is **identically** $EC_n^{\mathrm{top}}(Z; t, r)$ (independent of $q$).
   - Because each basis $\{b_\lambda(z_1, \dots, z_n)\}_{\lambda \vdash n}$ ($b \in \{m, s, h, e, p\}$) is linearly independent in $n$ variables (every $\lambda \vdash n$ has $\ell(\lambda) \le n$) and homogeneous of degree $n$, assuming `Conjecture~\ref{symconj}` (with $EC_6^{\mathrm{top}}, EC_7^{\mathrm{top}}$ unconditionally verified symmetric, and full $(q, t, r)$ symmetry of $EC_6, EC_7$ spot-checked in clean-room below), $[b_\lambda(Z)]\,EC_n(Z; q, t, r) = [b_\lambda(Z)]\,EC_n^{\mathrm{top}}(Z; t, r)$ identically in $\mathbb{Z}[q, t, r]$ for every $\lambda \vdash n$.
2. **Exact witness formulas (`COUNTEREXAMPLE.md` §2A–2B):** Every single reported coefficient and factorization was independently recomputed and confirmed verbatim:
   - **$n = 7$, Schur $\lambda = (3, 2, 2)$ ($\ell = 3$):** $[s_{(3,2,2)}]\,EC_7^{\mathrm{top}} = 168\, t^3 r^4 - 1176\, t^2 r^5 - 1344\, t r^6 = 168\, t r^4 (t^2 - 7tr - 8r^2)$ — mixed signs $(+168, -1176, -1344)$, and because $t^3 r^4$ and $t r^6$ have identical $(t, r)$-degree parities, opposite signs $(+168, -1344)$ persist under all sign substitutions $(q, t, r) \mapsto (\pm q, \pm t, \pm r)$.
   - **$n = 7$, Elementary $\lambda = (3, 3, 1)$ ($\ell = 3$):** $[e_{(3,3,1)}]\,EC_7^{\mathrm{top}} = -168\, t^3 r^4 - 504\, t^2 r^5 + 4704\, t r^6 = 168\, t r^4 (-t^2 - 3tr + 28r^2)$ — mixed signs $(-168, -504, +4704)$, likewise invariant under all sign flips of $(q, t, r)$.
   - **$n = 7$, Schur even-length parity violation:** $[s_{(2,2,2,1)}]\,EC_7^{\mathrm{top}} = +672\,t^3 r^4 + 3696\,t^2 r^5 + 3024\,t r^6 > 0$ ($\ell = 4$, even) vs. $[s_{(6,1)}]\,EC_7^{\mathrm{top}} = -840\,t^2 r^5 - 1560\,t r^6 < 0$ ($\ell = 2$, even), and $s_{(5,2)}, s_{(4,3)}, s_{(4,1,1,1)}, s_{(3,2,1,1)}, s_{(2,1^5)}$ are all strictly negative.
   - **$n = 6$, Schur odd-length parity violation:** $[s_{(2,2,2)}]\,EC_6^{\mathrm{top}} = +120\,t^2 r^4 + 120\,t r^5 > 0$ ($\ell = 3$, odd) vs. $[s_{(6)}] = -120\,t r^5$, $[s_{(4,1,1)}] = -180\,t^3 r^3 - 1044\,t^2 r^4 - 984\,t r^5$, $[s_{(3,2,1)}] = -180\,t^3 r^3 - 876\,t^2 r^4 - 696\,t r^5$, $[s_{(2,1^4)}] = -360\,t^5 r - 4920\,t^4 r^2 - 22680\,t^3 r^3 - 40344\,t^2 r^4 - 22344\,t r^5$ (all strictly negative, odd $\ell$), while all even-length $\lambda \vdash 6$ have strictly positive coefficients.
   - **Small $n$ & non-claim remarks:** Confirmed $n = 1, \dots, 5$ satisfy exact Schur sign $(-1)^{n - \ell(\lambda)}$ on $EC_n^{\mathrm{top}}$, and the $m, h, p$ bases remain integer and sign-coherent (including parity) on $EC_n^{\mathrm{top}}$ for all $n = 1, \dots, 7$.

---

## 3. Verbatim Execution & Independent Clean-Room Recomputation

### 3.1 Verbatim `verify.py` Execution & AST Audit

Command:
```bash
.venv/bin/python -B -W error -u targets/lee-1008.2194-signcoh-ce/verify.py
```
Exit code: `0` (empty stderr). Verbatim stdout:
```text
suite_1 PASS (EC_1..3 verbatim, EC_4 top=lead(q=0), EC_6..7 bf==sym)
suite_2 PASS (n=1..5 clean; n=6 sym 1512 terms; s_(2,2,2) parity violation)
suite_3 PASS (n=7 sym 6468 terms; s_(3,2,2) & e_(3,3,1) mixed under all sign flips)
ALL SUITES PASS
```
External AST audit of `verify.py`: stdlib-only imports (`math.comb`, `math.factorial`), `0` float/complex constants, `0` `ast.Div` (`/`), `0` `ast.Pow` (`**`), non-vacuous exact assertions.

### 3.2 Independent Clean-Room Verification (Auditor Scratch)

Implemented Lee's literal `L251–267` definition completely from scratch (using `itertools.permutations` + literal set-partition enumeration + exact `fractions.Fraction`, with NO code shared with `verify.py`) and computed all five symmetric bases ($m, s, h, e, p$) via **Dual Jacobi–Trudi** ($s_\lambda = \det(e_{\lambda'_i - i + j})$) and exact rational Gaussian elimination:

1. **Full $(q, t, r)$ symmetry spot-check at $n = 6, 7$:** Verified $EC_6(Z; 7, 3, 2) = -5522231700$ and $EC_7(Z; 7, 3, 2) = 124841606400$ are invariant under both transposition $(1\,2)$ and $n$-cycle $(1\,2\,\cdots\,n)$ (generating $S_n$).
2. **Literal symbolic $EC_6^{\mathrm{top}}$ and $EC_7^{\mathrm{top}}$:** Independently confirmed `1,512` nonzero terms at $n = 6$ and `6,468` nonzero terms at $n = 7$, both 100% symmetric in $z_1, \dots, z_n$.
3. **All five bases ($m, s, h, e, p$) via Dual Jacobi–Trudi + exact linear algebra:**
   - At $n = 6$: `m, h, e, p` all integer & sign-coherent; `s` has parity violation at odd $\ell$: `s_{(2,2,2)} = [0, 0, 0, 0, 120, 120]` vs. `s_{(6)} = [0, 0, 0, 0, 0, -120]`, `s_{(4,1,1)} = [0, 0, 0, -180, -1044, -984]`, `s_{(3,2,1)} = [0, 0, 0, -180, -876, -696]`, `s_{(2,1^4)} = [0, -360, -4920, -22680, -40344, -22344]` — **100% exact match**.
   - At $n = 7$: `m, h, p` all integer & sign-coherent; `s` has internal mixed signs at `s_{(3,2,2)} = [0, 0, 0, 0, 168, -1176, -1344]` plus even-length parity violation (`s_{(2,2,2,1)} = [0, 0, 0, 0, 672, 3696, 3024]` vs. `s_{(6,1)} = [0, 0, 0, 0, 0, -840, -1560]`); `e` has internal mixed signs at `e_{(3,3,1)} = [0, 0, 0, 0, -168, -504, 4704]` — **100% exact match**.
   - At $n = 1, \dots, 5$: confirmed exact Schur sign $(-1)^{n - \ell(\lambda)}$ and integer sign-coherence for $m, h, p$ across all $n = 1, \dots, 5$.

---

## 4. Minor Non-Blocking Cosmetic Nit

- **`N1` (`TARGET.md:L16`):** States `1008.2194.src (plain gzipped LaTeX file, 87,851 bytes)` — `87,851` bytes is the decompressed LaTeX size (`17,616` bytes gzipped on disk). Purely cosmetic; zero mathematical impact.

---

## 5. Final Verdict

**PASS (`counterexample, verified by exact computation`).** Ready for disjoint Gate 3 novelty & prior-art scan (excluding the Gate 2 watcher).
