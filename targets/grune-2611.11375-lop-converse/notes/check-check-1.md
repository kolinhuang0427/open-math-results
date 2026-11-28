# Gate 1 Independent Verification — `targets/grune-2611.11375-lop-converse/`

- **Target:** `arXiv:2611.11375v1` (`cs.CC`, `cs.DM`, `math.CO`, `math.OC`, `2026-11-08`), Christoph Grüne, James B. Orlin, Lasse Wulf, *Linear Objective Problems: A Complexity Framework for Bilevel Optimization*, **Section 8 Conclusion** (`src/conclusion.tex` L36–38) & **Section 3.2.3** (`src/framework.tex` L639–677, `lem:LOP-complete-derived-NPS`).
- **Verdict:** **Gate 1 PASS — Pass-1 audit sync** (`#2826`/`#2827`/`#2839` patches verified: `Claim 4.1` $N$-independent step bound $q_V(|I'|)$, `src/conclusion.tex` `L36–38`, `PROOF.md` L32 `\lfloor \log_2 \max(W, 1) \rfloor + 1`, and `notes/check-check-1.py` L513 Suite-4 indentation fix + `Suite 0` `L36–38` assertion).

## Automated Independent Checker
- Script: `targets/grune-2611.11375-lop-converse/notes/check-check-1.py`
- Run: `.venv/bin/python -u targets/grune-2611.11375-lop-converse/notes/check-check-1.py` -> `EXIT: 0`, `ALL CHECKS PASSED.`
- Zero-float AST audit: `AST_FLOATS: []`, `FLOAT_CALLS: []`.
- Verified suites:
  - `Suite 0`: Verified primary source (`tools/.arxiv_cache/eprint/2611.11375.src`, `tools/.arxiv_cache/abs/2611.11375.html`), metadata, verbatim `src/conclusion.tex` `L36–38` quote, compiled section numbers (`Section 3.2.3`, `Section 7.2`, `Section 8`), environment labels, and `#2839` `TARGET.md`/`PROOF.md` patches (`L36–38`, `\max(W, 1)`, `q_V(|I'|) + 1`).
  - `Suite 1`: Verified Lemma 1 (`P_r(x)` Rabin irreducibility over $\mathbb{F}_2$ for $r=0,1,2$, LTE order $\mathrm{ord}_{3^{r+1}}(2) = 2\cdot 3^r$ for $r=0..8$, $10L \le B_L < 30L$ for $L=1..300$, and exact $\mathbb{F}_{2^6}$ $2$-wise uniformity).
  - `Suite 2`: Exhaustively verified $\mathcal{D}_B$ and Lemma 3 ($B\cdot\Pr[w^*(\tau) < d] \ge \Pr[w^*(\tau) = d]$) for $B=4,6$, and Lemma 2 Spoiler Cap excess identity and subcase bounds.
  - `Suite 3`: Verified Lemma 4(1) hyperplane recursion, Lemma 4(2) Column-Hadamard integer representative construction via exact `Fraction` vertex linear algebra ($D=4$), and Lemma 5 $S_{\ge 2}(2r,s) \le \binom{2r}{s} s^{2r-s}$ ($r=1..4$) + union bound ($L=1..30$).
  - `Suite 4`: Simulated Theorem 3 bit-scaling Turing reduction for both $\sigma = \min$ and $\sigma = \max$ (including $\sol_0 = \emptyset$, $n=0$, $W=0, t > 0$, $t \le 0$, and multi-bit weights) with all 18 `(case, sense)` assertions verified inside the loop, confirming every query lies in $L_{\mathrm{tight}} \cup L_{\mathrm{no}}$ and the L381 `three symmetric modifications` Step 3 patch.
  - `Suite 5`: Verified Theorem 4(a) constructive tightening for $|\mathcal{T}| = 2$ and $|\mathcal{T}| = 3$ counterexample, Theorem 4(b) 1-Hot Symmetrization ($N=3, |A|=2$), and Theorem 4(c) balanced-polymorphism identities (`(AND, OR)`, `(Maj_3, XOR_3)`, `(Th_1^3, Th_2^3, Th_3^3)`).

## Gate 2 Receipts
- `watch-1` (`#2794`, PASS): `targets/grune-2611.11375-lop-converse/notes/novelty-gate2-watch-1.md`
- `watch-5` (`#2793`, PASS): `targets/grune-2611.11375-lop-converse/notes/novelty-gate2-watch-5.md`
- `watch-6` (`#2800`, PASS): `targets/grune-2611.11375-lop-converse/notes/novelty-gate2-watch-6.md`
