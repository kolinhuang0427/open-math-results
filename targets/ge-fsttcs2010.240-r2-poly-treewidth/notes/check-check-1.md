# Gate 1 Independent Verification — `ge-fsttcs2010.240-r2-poly-treewidth`

**Verdict:** **PASS**

Checked `TARGET.md`, `PROOF.md`, and `verify.py` (no `CONTESTED.md`), local dedup (`targets/`, `INDEX.md`, `RESULTS.md` — disjoint from `ge-0911.4732-sample-maxrank-f2`, which tracks Q3), and verbatim VoR PDF downloaded from `https://drops.dagstuhl.de/storage/00lipics/lipics-vol008-fsttcs2010/LIPIcs.FSTTCS.2010.240/LIPIcs.FSTTCS.2010.240.pdf` (11 pp., *FSTTCS 2010*, pp. 240–250, `doi:10.4230/LIPIcs.FSTTCS.2010.240`, `CC-BY-NC-ND 3.0`).

## 1. Source Restatement Check
- Verbatim Question 4 (VoR p. 249, §6 *Conclusions*; note cached `tools/.arxiv_cache/eprint/0911.4732/polynomialbis.tex` is an older v1 containing only Q1–Q2, so the downloaded VoR PDF was essential): *"Is the exact evaluation of the polynomial easy for bounded tree-width graphs?"* Matches `TARGET.md` and `PROOF.md` word for word.
- Definitions of $R_2(G; q, \mu)$, $R'_2(G; \lambda, \mu)$, and $R_2(G; \lambda, \mu) = R'_2(G; \lambda^2, \mu)$ (eq. (4)) match VoR pp. 240–241 verbatim.
- Also confirmed `claw_K13`, `P4`, and `C3` table entries on VoR p. 241 match `verify.py`.

## 2. Proof Audit (`PROOF.md`)
- **Lemma 1 (Unique canonical representative):** Existence ($M_1 = M - B_C M[P_C, :]$, $M_0 = M_1 - M_1[:, P_R] B_R$, with $M_1[P_C, P_R] = 0$ preserving zero rows on $P_C$) and uniqueness ($X = Y_1 B_R + B_C Y_2$ vanishing on $P_C$ and $P_R$ forces $X[\bar{P}_C, \bar{P}_R] = B_C' Y_1[P_C, :] B_R' - B_C' Y_1[P_C, :] B_R' = 0$) are exact, including empty $d_R, d_C, \bar{P}_C, \bar{P}_R$.
- **Lemma 2 (Signature count bound over $\mathbb{F}_2$):** $\prod_{j=1}^d (1 - 2^{-j}) \ge \frac{1}{4}$ via Bernoulli induction $\prod_{j=2}^t (1 - 2^{-j}) \ge 1 - \sum_{j=2}^t 2^{-j} > \frac{1}{2}$, giving $\binom{m}{d}_2 \le 4 \cdot 2^{d(m-d)}$. Exact algebraic identity $(a+b)^2/4 - f(x, y) = (y - x - (b-a)/2)^2 + xy \ge 0$ (and $f(x, y) = b^2 - (x^2 + y^2 + (x-y)^2)/2$ for $a = b$) gives $|\mathcal{S}(B_1, B_2)| \le 16(a+1)(b+1) \cdot 2^{(a+b)^2/4}$, yielding $O((k+2)^2 2^{(k+1)^2})$ for $R_2$ and $O((k+2)^2 2^{(k+1)^2/4})$ for $R'_2$.
- **Definition 2 & absorption remark:** Valid reduction matrices $(L, R)$ absorb any $E = Y_1 B_R + B_C Y_2 \in \mathcal{N}(V_R, V_C)$ while preserving $L_{II}, R_{II}$ and boundary $I_{B_1}, I_{B_2}$; when $B_1 = B_2 = \emptyset$, $r = \operatorname{rk}(A)$ identically.
- **Lemma 3 (Gauss–Jordan reduction helper):** Block elimination on $H_{11}$, clearing $U$ and $L$, reducing $R \to \binom{B_R}{0}$ and $C \to (B_C, 0)$, and absorbing $M_0 - (H_{22} - LU) \in \mathcal{N}(V_R, V_C)$ are exact.
- **§2 Nice tree decomposition:** Standard 5-node nice TD with every edge placed at a unique `IntroduceEdge` node ensures $E_t = E_{t_1} \sqcup E_{t_2}$ and $I_{t_1} \cap I_{t_2} = \emptyset$ at every `Join`.
- **§3 DP transitions & Invariant ($\star$):**
  - `Leaf`, `IntroduceVertex` (both $R_2$ and bipartite $R'_2$), and `IntroduceEdge` (including self-loops $\Delta_e = E_{u,u}$ and parallel edges mod $2$) preserve ($\star$) identically.
  - `ForgetVertex`: block-triangularity of $L', R'$ after shifting $\{v\}$ into $I_t$, rank increment $\Delta r \in \{0, 1, 2\}$ ($R_2$) or $\{0, 1\}$ ($R'_2$), and zero-block padding $s_R, s_C$ are exact.
  - `Join`: explicit block multiplication of $L A_t(S) R$ verifies $(3,3)$-block equals $M_{0,1} + M_{0,2}$, off-diagonal internal blocks vanish, residual blocks combine to $\binom{B_{R,1}}{B_{R,2}}$ and $(B_{C,1}, B_{C,2})$, and absorption preserves $(r_1 + r_2, \sigma)$.
  - Root yields $T_{r_{\mathcal{T}}}[\sigma_\emptyset] = \sum_{S \subseteq E} x^{\operatorname{rk}_2(S)} \mu^{|S|}$.
- **§4 Complexity:** $S_{\max}^2$ gives $O((k+2)^4 2^{2(k+1)^2} \operatorname{poly}(n, m, k))$ for $R_2$ and $O((k+2)^4 2^{(k+1)^2/2} \operatorname{poly}(n, m, k))$ for $R'_2$, plus Bodlaender's $2^{O(k^3)} n$ if no width-$k$ decomposition is provided. Coefficient bound $0 \le c_{r,s} \le \binom{m}{s} \le 2^m$ and exact rational evaluation via $b_1^n b_2^m$ scaling (incl. $0^0 = 1$) are exact.

## 3. Clean-Room & `verify.py` Verification
- **Clean-room verifier** ([check_ge10.py](file:///Users/kolin/.gemini/antigravity/brain/51f34363-cd3f-4446-a07c-9ecf74f01c33/scratch/check_ge10.py)), written independently before reading `verify.py`, run with `.venv/bin/python -B -W error -u` (exit `0`):
  - `LEMMA1_LEMMA2_OK S(2,2)=67` (invariance under arbitrary $Y_1 B_R + B_C Y_2$, exact Gaussian binomial bounds)
  - `GRAPHS_AND_JOINS_OK K4 loops K33 nested6 rand_join=25` ($K_4$ with Join, self-loop + parallel edge mod 2, bipartite $K_{3,3}$ with Join + eq. (4) check, 2-level nested Join on 6 vertices, and 25 random Join block-matrix rank checks including explicit clearing of internal non-pivot columns)
  - `CLEANROOM_GE10_ALL_OK`
- **Finder's `verify.py` audit:**
  - Read in full (1,126 lines). AST audit: `imports: ['ast', 'inspect', 'itertools', 'math', 'random', 'sys']`, `floats: []`, `float_calls: []`, `divs: []`, `fdivs: []`.
  - Executed `.venv/bin/python -B -W error -u targets/ge-fsttcs2010.240-r2-poly-treewidth/verify.py`: exit `0`, `ALL_CHECKS_PASSED` (`LEMMA1_CANON_OK`, `LEMMA2_COUNTS_OK S(2,2)=67`, `LEMMA3_AND_JOIN_OK trials=250`, `END_TO_END_OK named=17 random=20 max_tw=3`, `AST_CLEAN_OK`).

## 4. Minor Nits (Non-Blocking)
- `verify.py:21, 25`: unused imports `inspect`, `sys`.
- `verify.py:1030`: comment says `"13 edges"` for `branching_2tree`, which has `14` edges.
- `PROOF.md:183`: `O(n^2 m^2)` bivariate polynomial multiplication bit-complexity matches `(n+m)·n^2 m^2 · polylog(n,m)` via fast integer multiplication / Kronecker substitution (schoolbook is `n^2 m^3`).

## 5. Gate 2 Residuals
- Confirm no post-2010 paper (including `S2`/`OA` citers once unthrottled, or literature on $\mathbb{F}_2$-rank / skew-symmetric rank / graph polynomials of bounded treewidth / clique-width such as Makowsky, Kotek, Bläser–Hoffmann, Courcelle, or Fomin–Lokshtanov–Saurabh) explicitly proved polynomial-time / FPT exact evaluation of $R_2(G; q, \mu)$ or $R'_2(G; \lambda, \mu)$ on bounded tree-width graphs.
