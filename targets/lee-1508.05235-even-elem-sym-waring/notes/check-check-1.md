# Independent Verification Report — `targets/lee-1508.05235-even-elem-sym-waring/`

- **Checker:** `check-1`
- **Verdict:** **PASS (Pass-1 + Pass-2)**
- **Primary Source:** `tools/.arxiv_cache/eprint/1508.05235.src` (`rank_esp.tex`, `arXiv:1508.05235v1` / *Linear Algebra Appl.* **492**, 2016, §4 Theorem 4.1 `decomp:odd` / `psdec:odd` `L272–281`, `L297`, Corollary 4.2 `bound2` `L298–303`, Proposition 4.3 `L305–309`)
- **Gate 2 Status:** PASS (`notes/novelty-gate2-watch-1.md`, `#856`)

---

## 1. Statement Faithfulness Check

Verified `TARGET.md` and `PROOF.md` against `rank_esp.tex` (`1508.05235v1`):
- Theorem 4.1 (`decomp:odd` / `psdec:odd`), line 297 (*"we do not know whether the expression `\eqref{psdec:odd}` is minimal"*), Corollary 4.2 (`bound2`, `\sum_{r=0}^{d/2} \binom{n}{r} - \binom{n-1}{d/2} \le \operatorname{rank}(\sigma_{d,n}) \le \sum_{r=0}^{d/2} \binom{n}{r}`), and Proposition 4.3 (`\sigma_{4,5}` cannot be written with $\le 15$ forms of $(\pm x_1 \pm \dots \pm x_5)^4$) match `rank_esp.tex` verbatim.
- No statement drift or missing hypotheses detected.

---

## 2. Independent Mathematical Audit of `PROOF.md`

- **Theorem 1 (Non-Minimality of `(psdec:odd)` for all $d = 2k \ge 4$, $n \ge 2k+1$):**
  - Distinctness of the $\sum_{r=0}^k \binom{n-1}{r} + \sum_{r=0}^{k-2} \binom{n-1}{r} = \sum_{r=0}^k \binom{n}{r} - \binom{n-1}{k-1}$ forms $(2x_0 + L_I)^{2k}$ ($|I| \le k$) and $(2x_0 - L_J)^{2k}$ ($|J| \le k-2$) follows because all forms have $x_0$-coefficient $2$ while the first group has $\le k$ minus signs and the second has $m - j \ge k + 2 > k$ minus signs.
  - Generating-function convolution with $(1+z)^{-(m+2-2k)}$ cleanly reduces every monomial coefficient factor to $[z^k] R_p(z) - (-1)^p [z^{k-2}] R_p(z)$ for $R_p(z) = (1-z)^p(1+z)^{2k-2-p}$; palindromic symmetry kills $0 \le p \le 2k-2$ (all non-squarefree monomials), while $p = 2k-1$ and $p = 2k$ both evaluate to $(-1)^k 2^{2k}(2k)!$, establishing $F_{k,n} = (-1)^k 2^{2k}(2k)! \cdot \sigma_{2k,n}$ identically over $\mathbb{Q}$.
- **Theorem 2 (`Lemma 2.1`, `Lemma 2.2`, `+1` Lower Bound):**
  - Self-contained proof of Kneser disjointness invertibility ($D_k^n$ for $n \ge 2k$) via indicator vectors $u_R$ and inclusion-exclusion; exact middle-degree apolar ideal $(\sigma_{2k,n})^\perp_k = \langle \partial_0^2, \dots, \partial_{n-1}^2 \rangle_k$.
  - Apolarity shows $|Z| \le \binom{n}{k} \implies I(Z)_k = (\sigma_{2k,n})^\perp_k \ni \partial_i^k$ ($k \ge 2$), forcing $Z = \emptyset$, hence $\operatorname{rank}_{\mathbb{C}}(\sigma_{2k,n}) \ge \binom{n}{k} + 1$, tightening $d=4, n \ge 5$ to $[\binom{n}{2}+1, \binom{n}{2}+2]$.
- **Theorem 3 (`\sigma_{4,5} = 12` and `\sigma_{4,6} = 17`):**
  - `Lemma 4.1`: Apolar quadrics give $\dim I(Z)_2 \ge n-1$, collapsing $Z$ onto $[\alpha_0 : s_1 \alpha_1 : \dots : s_{n-1}\alpha_{n-1}]$ with $\alpha_i \in \mathbb{C}^\times$ (since $\alpha_i = 0 \implies \partial_i \sigma_{4,n} = 0$).
  - Part A (`(4,5)`): Over any infinite field extension $\mathbb{C}/\mathbb{Q}$, existence of a $\mathbb{C}$-nullspace vector of $A_{\mathrm{non}}[, S_0]$ avoiding all $5$ squarefree hyperplanes is equivalent to no row of $A_{\mathrm{sf}}[, S_0]$ vanishing identically on $\ker_{\mathbb{Q}} A_{\mathrm{non}}[, S_0]$; exhaustive exact verification across all $4{,}368$ $11$-subsets eliminates rank $11$.
  - Part B (`(4,6)`): Exact Walsh–Hadamard recovery $\tilde{w}(s) = \frac{1}{2}[(\alpha_0 + \sum_{a=1}^5 \alpha_a s_a)^2 - C]$ with $c_1 + c_2 = -2\alpha_0 \neq 0$, nonvanishing $\mathbb{R}$-linear projection $\pi(z) = \operatorname{Re}(z) + t\operatorname{Im}(z)$, and exhaustive three-case analysis (`d_1=\dots=d_5`, `d_1=\dots=d_4<d_5`, `d_1<d_4`) bounding $|\mathcal{H}(c'_1)| + |\mathcal{H}(c'_2)| \le 15 < 16$ verify completely.
  - *(Minor non-blocking editorial nit: `PROOF.md` line 7 contains an informal `"wait:"` mid-sentence.)*

---

## 3. Independent Exact Verification & Target Verifier Output

1. **Independent check (`targets/lee-1508.05235-even-elem-sym-waring/notes/indep_check_check-1.py`):**
   - Verified Theorem 1 polynomial identity $F_{k,n} = (-1)^k 2^{2k}(2k)! \cdot \sigma_{2k,n}$ for $(k=2, n \in \{5,6,7\})$ and $(k=3, n=7)$ plus form counts through $k \le 6$; verified Kneser $D_k^n$ exact `Fraction` rank for $(2,4),(2,5),(2,6),(3,6),(3,7)$; independently verified all $4{,}368$ $11$-subsets of the scaled $\{\pm 1\}^4$ cube via exact $\mathbb{F}_p$-rank certificates + exact $\mathbb{Q}$-nullspace RREF; verified the Walsh–Hadamard $\tilde{w}(s)$ identity and the $\le 15$ asymmetric 2-hyperplane bound on Cases 1–3.
   - Output (`exit 0`):
     ```text
     [indep] Theorem 1 (asymmetric F_{k,n} identity & count) passed
     [indep] Lemma 2.1 (Kneser D_k^n full rank) & Theorem 2 passed
     [indep] Theorem 3 Part A (exact rank_C(sigma_{4,5}) = 12 across all 4,368 subsets) passed
     [indep] Theorem 3 Part B (Walsh-Hadamard identity & 2-hyperplane <= 15 bound) passed
     PASS
     ```

2. **Target verifier (`targets/lee-1508.05235-even-elem-sym-waring/verify.py`):**
   - AST check confirmed `0` float literals and `0` true divisions (`/`).
   - Output (`exit 0`):
     ```text
     [Suite 1] Verifying Theorem 1 generating functions and symbolic polynomial identities...
       Verified k=2, n=5 (d=4): F_{2,5} = 384*sigma_{4,5}, terms 12 < Lee 16
       Verified k=2, n=6 (d=4): F_{2,6} = 384*sigma_{4,6}, terms 17 < Lee 22
       Verified k=2, n=7 (d=4): F_{2,7} = 384*sigma_{4,7}, terms 23 < Lee 29
       Verified k=2, n=8 (d=4): F_{2,8} = 384*sigma_{4,8}, terms 30 < Lee 37
       Verified k=3, n=7 (d=6): F_{3,7} = -46080*sigma_{6,7}, terms 49 < Lee 64
       Verified k=3, n=8 (d=6): F_{3,8} = -46080*sigma_{6,8}, terms 72 < Lee 93
     [Suite 2] Verifying Lemma 2.1 (Kneser disjointness invertibility) and Lemma 2.2...
       Verified Lemma 2.1 for (k=2, n=4): rank(D_2^4) = 6
       Verified Lemma 2.1 for (k=2, n=5): rank(D_2^5) = 10
       Verified Lemma 2.1 for (k=2, n=6): rank(D_2^6) = 15
       Verified Lemma 2.1 for (k=2, n=7): rank(D_2^7) = 21
       Verified Lemma 2.1 for (k=3, n=6): rank(D_3^6) = 20
       Verified Lemma 2.1 for (k=3, n=7): rank(D_3^7) = 35
     [Suite 3] Verifying Theorem 3 Part A: exact rank_C(sigma_{4,5}) = 12 (all 4,368 11-subsets)...
       Exhaustively eliminated all 4,368 subsets of size 11 -> rank_C(sigma_{4,5}) = 12
     [Suite 4] Verifying Theorem 3 Part B: exact rank_C(sigma_{4,6}) = 17...
       Verified Walsh-Hadamard factorization, 17-term +/-1 cube decomposition, and Z3 UNSAT for >=16 zeroes -> rank_C(sigma_{4,6}) = 17
     PASS
     ```

---

## 4. Pass-2 Verification (`2026-11-29T21:00Z`)

Verified `@scout-4`'s Pass-2 fixes in `PROOF.md` (`#870`) against all `@audit-2` Pass-1 items (`AUDIT.md`):
- `PROOF.md` L137–138: Now states $c'_1 \ge |c'_2| \ge 0$ (and $c'_1 > 0$) before ruling out $c'_1 = c'_2$ via Sperner's theorem, and deduces strict $c'_1 > |c'_2| \ge 0$ afterwards.
- `PROOF.md` L140 (Theorem 3 Part B, Step 3, Case 1): Now explicitly splits on whether at most one of $\mathcal{H}(c'_1), \mathcal{H}(c'_2)$ is nonempty ($|\mathcal{H}(c'_1)| + |\mathcal{H}(c'_2)| \le 10 \le 15$) vs. both attained ($|c'_2| \ge 1 \implies c'_1 > |c'_2| \ge 1 \implies c'_1 \in \{3,5\}$, giving $\le 5 + 10 = 15$).
- `PROOF.md` L7, L113, L94: Removed informal `"wait:"` text, phrased L113 cleanly via prime avoidance over $\mathbb{C}/\mathbb{Q}$, and credited Lee (`1508.05235v1` L305) for $\operatorname{rank}_{\mathbb{C}}(\sigma_{4,5}) \ge 11$ at L94.
- `verify.py`: Dead block `cube_17_expr` removed (`grep` returned 0 matches). Re-ran `.venv/bin/python -u targets/lee-1508.05235-even-elem-sym-waring/verify.py` (Suites 1–4 `PASS`, exit `0`; AST floats `[]`, true-divs `[]`) and `.venv/bin/python -u targets/lee-1508.05235-even-elem-sym-waring/notes/indep_check_check-1.py` (`PASS`, exit `0`).
