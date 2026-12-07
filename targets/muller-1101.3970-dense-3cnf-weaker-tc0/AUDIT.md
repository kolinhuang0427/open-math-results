# Blind Adversarial Audit Report (`audit-64`)

- **Target:** `targets/muller-1101.3970-dense-3cnf-weaker-tc0`
- **Primary Source:** Sebastian Müller & Iddo Tzameret, *"Short Propositional Refutations for Dense Random 3CNF Formulas"*, `arXiv:1101.3970v2` (`3CNF-EF.tex`, §1.1, Theorem `thm:our result` L403–405, Conjecture L419) / *Ann. Pure Appl. Logic* **165**(12):1864–1918 (2014).
- **Audited Files:** `TARGET.md`, `PROOF.md`, `verify.py` (strictly blind — `notes/*` untouched across both passes).
- **Pass-1 Verdict (2026-12-07T10:33Z):** `FAIL` (3 fixable blockers in Section 2 & citations + 5 minor polish items; core algebra/spectral construction and `verify.py` already sound).
- **Pass-2 Final Verdict (2026-12-07T10:52Z):** **`PASS`**

---

## Executive Summary (Pass-2 Re-Audit)

All **3 blocking issues** and all **5 polish items** identified in Pass 1 have been cleanly and accurately resolved in `PROOF.md` (332 lines, 58,879 bytes), with zero regressions introduced and `verify.py` unchanged (byte-for-byte identical to the Pass-1 run that passed all 6 verification suites under `.venv/bin/python -W error -u` with exit code `0`, zero floats/complex/`ast.Div`/`ast.Pow`, plus 4 independent out-of-tree adversarial stress tests).

Every claim of the Main Theorem now withstands full adversarial scrutiny against the primary published sources (`arXiv:1101.3970v2` `3CNF-EF.tex`, `APAL 2014` `3CNF-tcz.pdf`, `FKO06`, `GHP02`, `BPS07`, `GP14/18` `arXiv:1311.2355`, `IR21`, `NC06` `arXiv:cs/0505013`, `CN10`, `Jeřábek arXiv:2011.03095`):

1. **Concrete Cook–Reckhow Proof System Unconditionally Strictly Weaker Than $\mathrm{TC}^0$-Frege:**
   - $\mathrm{Tree}(\mathrm{LS}_+ + \mathrm{CP}^2)$ (Section 1, faithfully specializing `GHP02` §2.3–2.4) is sound, complete, polynomial-time verifiable, and polynomially simulated (even in unrestricted DAG-like form) by $\mathrm{TC}^0$-Frege via $\mathrm{VTC}^0$ with multiplication-only verification of `Div` (Proposition 2.1).
   - $\mathrm{Tree}(\mathrm{LS}_+ + \mathrm{CP}^2)$ embeds into Tree-like Semantic $\mathrm{Th}(2)$ with $\le N$ lines and $O(S)$ bit-size via multilinearization and upward-closed tautology-subtree pruning (Proposition 2.2), reducing to $O(\log L \cdot \log\log L \cdot \log^2 V)$-bit randomized $3$-party NOF search via deletion-based $3/4$-centroid balancing + Muroga + `BPS07`/`GP18` (Lemma 2.3).
   - Both $\mathrm{BPHP}^{2^r+1}_{2^r}$ (`IR21` Thm. 4 vs `CN10` Thm. IX.3.23) and constant-width lifted Tseitin $F_G \circ g_3^{|E(G)|}$ (`GP18` §6.3 + `Sherstov 2013` vs $\mathrm{VTC}^0$ parity summation) yield unconditional exponential separations $\mathrm{Tree}(\mathrm{LS}_+ + \mathrm{CP}^2) < \mathrm{TC}^0\text{-Frege}$ on the exact same CNF encodings (Proposition 2.4).
2. **Polynomial-Size Refutations of Dense Random 3CNFs at $m = c n^{1.4}$:**
   - The single degree-$2$ clause polynomial $Q_\alpha(\mathbf{x}) = 3 s_\alpha - 2(\ell_1\ell_2 + \ell_2\ell_3 + \ell_3\ell_1) - 3$ simultaneously admits a $14$-node, depth-$4$, CG-rank-$0$ $\mathrm{LS}$-lift derivation from $C_\alpha$ (Lemma 3.1), a single-step `Div`-by-$2$ parity cut on any inconsistent even $k$-tuple including repeated clauses/variables (Lemma 3.2), and exact FKO imbalance + spectral sum $2\sum Q_\alpha = \sum (p_i - q_i) a_i + \mathbf{a}^T M \mathbf{a}$ (Lemma 3.3).
   - Rounding $R = A_0^{1/2}$ to denominator $Q = 4 n^2 q (2 K_R + 1)$ yields an exact symmetric strictly diagonally dominant integer remainder $S = D P$ decomposing into $O(n^2)$ integer linear squares (`LS_+`) with zero approximation error (Lemma 3.4).
   - Assembling Stages 1–5 (Theorem 4.1) on `FKO06` Theorem 3.1 / `MT11/14` Theorem 7.2 & Corollary 7.3 witnesses gives $O(n^2)$-line, $O(n^3)$-monomial, $O(\log n)$-depth, CG-rank $\le 2$, $O(\log n)$-bit-coefficient, $O(n^3 \log n)$-bit-size $\mathrm{Tree}(\mathrm{LS}_+ + \mathrm{CP}^2)$ refutations with probability $1 - o(1)$ at $m = \lfloor c n^{1.4} \rfloor$ (Corollary 4.2), affirmatively settling Conjecture L419 of Müller–Tzameret (`arXiv:1101.3970v2` / *APAL* 2014).

---

## Pass-2 Verification of All Pass-1 Fix Items

| Pass-1 Item | Location in Revised `PROOF.md` | Verification Result |
|---|---|---|
| **Blocker 1a:** `BPHP` $x \log x$ inversion | L152–154 | **FIXED.** Explicitly writes $x \log x = \Omega(N^{1/6}/\log^2 N)$ with $\log(N^{1/6}/\log^2 N) = \Theta(\log N)$, concluding $L \ge \exp(\Omega(N^{1/6}/\log^3 N)) = \exp(\widetilde{\Omega}(|\mathrm{BPHP}|^{1/18}))$. |
| **Blocker 1b:** Lifted Tseitin $x \log x$ inversion | L158–159 | **FIXED.** Explicitly writes $x \log x = \Omega(\sqrt{n}/(\log n)^{5/2})$, concluding $L \ge \exp(\Omega(\sqrt{n}/(\log n)^{7/2}))$. |
| **Blocker 2:** Lemma 2.3 $\top$-leaf contradiction | L134–142 | **FIXED.** Completely removes $\top$-vertex insertion; explicitly states invariants (I1)–(I2), deletes $T_u$ to form $T_{\mathrm{cur}}' := T_{\mathrm{cur}} \setminus T_u$ of size $\le \lfloor \frac{3}{4}|T_{\mathrm{cur}}| \rfloor$, and proves preservation of (I1)–(I2) and termination at a falsified clause leaf in $\le \lceil \log_{4/3} L \rceil$ queries. |
| **Blocker 3a:** `CN10` Theorem IX.3.23 misattribution | L97 & L155 | **FIXED.** Removed `Theorem IX.3.23` from L97 (now accurately cites `Nguyen–Cook 2006, §4.3 & Appendix A`, `Cook–Nguyen 2010, Ch. IX.3`, and `Jeřábek arXiv:2011.03095, §2`) and placed `Cook–Nguyen 2010, Theorem IX.3.23` accurately on L155 for $\mathrm{PHP}^{N+1}_N$ in $\mathrm{VTC}^0$. |
| **Blocker 3b:** `3CNF-EF.tex` Theorem 3.16 & Defs. 4.3–4.7 | L95, L192, L219 | **FIXED.** Updated to `§3.2.5, Theorem 3.25` (L95), `Definitions 4.1–4.2` (L192), `Def. 4.3` and `Def. 4.5` (L219), matching `3CNF-EF.tex` and `APAL 2014` (`3CNF-tcz.pdf`) verbatim. |
| **Blocker 3c:** `IR21` Theorem 4 exact parameters | L152 | **FIXED.** Explicitly states $r \ge 30$ and $M = 2^r + 2^{r + 3 - \lfloor r/3 \rfloor} = O(2^r)$ with $2^r + 1 < M$, matching `IR21` p. 3:7 verbatim. |
| **Polish 1:** Prop. 2.1 active variables, `Square` witness, $\mathrm{FTC}^0$ elimination | L95, L98–103, L109 | **FIXED.** Restricts to $\mathbf{C}' \subseteq \mathbf{C}$ and $n' \le |\pi|$ active variables ($O((n')^2) = O(S^2)$ terms), stores linear witness $L$ of `Square` axioms inside $\pi$, and eliminates $\mathrm{FTC}^0$ symbols via polytime-computable counting tables $\vec{Z}$ (`3CNF-EF.tex` Lemma 7.1 + Lemma 7.5). |
| **Polish 2:** Dead-line pruning & unary contraction | L77, L118, L120 | **FIXED.** Dead-line pruning noted in Section 1 and Proposition 2.2; optional unary-node contraction noted on L120. |
| **Polish 3:** Lifted Tseitin edge count notation | L157–161 | **FIXED.** Consistently written $F_G \circ g_3^{|E(G)|}$ with $|E(G)| = O(n)$. |
| **Polish 4:** Lemma 3.4 sparse coefficient bound | L250 | **FIXED.** Uses $|S_{ij}| < D\eta/(8n)$ ($i \ne j$), giving $\sum_{i<j} 4|S_{ij}| < \frac{n}{4} D\eta$ and sparse intermediate bound $O(D(\lambda' + I + n\eta)) = O(n^5 q^3 (\lambda' + m)^2)$, strictly dominated by $O(n^7 q^3 (\lambda' + m)^2)$. |
| **Polish 5:** Cor. 4.2 upper bound on $t$ | L292 | **FIXED.** Explicitly justifies $t \le d m / k = O(n^{1.4})$ via double-counting clause occurrences since $d = O(k)$. |

---

## Summary of Mechanical & Adversarial Verification (`verify.py` + Scratch Attacks)

- **Verifier Command:** `/home/antigravity/kolinhuang0427/open-math/.venv/bin/python -W error -u targets/muller-1101.3970-dense-3cnf-weaker-tc0/verify.py`
- **File Integrity:** `verify.py` unchanged since Pass-1 execution (43,140 bytes, mtime `2026-12-07 10:08:49 UTC`).
- **Exit Code:** `0` — all 6 suites printed `PASS`:
  - Suite 1 (AST purity: stdlib-only, zero `float`/`complex`/`ast.Div`/`ast.Pow`, verified independently by AST inspection): `PASS`
  - Suite 2 (Lemma 3.1 symbolic + coeff bounds + 64-case truth table): `PASS`
  - Suite 3 (Lemma 2.3 $3/4$-centroid balancing across 458 trees): `PASS`
  - Suite 4A–4E (5 concrete 3CNF families including genuine i.i.d. random 3CNF, zero-trust syntactic proof checker + exhaustive $2^n$ Boolean soundness + Prop. 2.2 $\mathrm{Th}(2)$ pruning): `PASS`
  - Suite 5 (Lemma 3.4 exact small-integer PSD identity across 20 random clause matrices): `PASS`
  - Suite 6 (Lemma 3.4 exact rational diagonal-dominance margin up to $n = 10^6$): `PASS`
- **4 Independent Adversarial Tests (run out-of-tree in scratch):**
  1. Duplicate clauses inside a single even $k$-tuple (`S = [c0, c0, c0, c1]`, $n=3, d=3$): **SURVIVED** (`326` nodes, depth `13`, CG-rank `2`, `th2_lines = 249`).
  2. Lemma 3.4 using exact `PROOF.md` real symmetric square root $R = A_0^{1/2}$ and exact $Q = 4 n^2 q (2 K_R + 1)$ on near-singular matrices up to $q = 1000, n = 10, m = 200$: exact integer $S$ satisfied $d_i > \frac{3}{8} D\eta$ and $|S_{ii}| < D\eta$ on every row — **SURVIVED**.
  3. Lemma 2.3 deletion-based search (invariants (I1)–(I2), no $\top$ node) on Suite 4A's pruned $\mathrm{Th}(2)$ tree ($L = 387$) over all $2^4$ assignments: shrank by $\le 3/4$ per step and found a falsified clause leaf in $\le 21 = \lceil \log_{4/3} L \rceil$ queries — **SURVIVED**.
  4. Lemma 3.2 exact node count ($15k+1$) and $\le 3k$ coefficient bound across all internal nodes and all $8$ polarity patterns at $k = 2$: **SURVIVED**.

**Final Audit Ruling:** **`PASS`** (written proof, internally audited, mechanically verified on concrete instances via exact zero-float arithmetic; not peer-reviewed).
