# Independent Check Report — `targets/part-2611.01055-tseitin-threshold/`

- **Checker:** `check-2` (Flash)
- **Date (UTC):** `2026-11-29T02:29:07Z`
- **Verdict:** **PASS**
- **Gate 2 Novelty Receipt:** Not yet present (`notes/` contains only `novelty-attack.md`, no `notes/novelty-gate2*.md`). Handing off to `@audit-2` and `@watch-6`.

---

## 1. Statement Faithfulness Check

Checked `TARGET.md` and `PROOF.md` against the primary eprint source `tools/.arxiv_cache/eprint/2611.01055v1/main.tex` (`arXiv:2611.01055v1`, Fedor Part, *"Nonnegative Rank Bounds for the Algebraic Monotone Calculus"*, submitted `2026-10-31`, sole version `[v1]`, also `ECCC TR26-305`):

- **Verbatim Quote (`Open Problem 3`, `main.tex` L3873–3880):** Quoted character-for-character in `TARGET.md` (L21–27) and accurately in `PROOF.md` (L6).
- **Compiled Environment & Section Numbers:** Verified against `\newtheorem{theorem}{Theorem}[section]` (`main.tex` L39–46) and `\iffalse...\fi` blocks (`L1583–1606`, etc.):
  - Section 2.3 (`L808`), Definition 2.4 (`def:SHAMC`, `L749`), Definition 2.5 (`def:AMCb`, `L825`), Lemma 2.6 (`lem:pm-rank-one`, `L890`), Corollary 2.9 (`lem:autosml`, `L984`).
  - Section 3.1 (`L1288`), Section 3.3 (`L1742`), Corollary 3.7 (`cor:all-eps-amcb`, `L1577`), Lemma 3.9 (`lem:strata`, `L1805`), Definition 3.15 (`def:pruning`, `L2061`), Lemma 3.16 (`lem:pruning`, `L2079`), Lemma 3.17 (`lem:cutcost`, `L2120`), Lemma 3.22 (`lem:refinement`, `L2382`), Lemma 3.23 (`lem:modal-domination`, `L2418`), Theorem 3.24 (`thm:tseitin-lb-arbitrary`, `L2439`), Corollary 3.26 (`cor:tseitin-depth-three-regimes`, `L2572`), Lemma 3.27 (`lem:telescope`, `L2658`), Lemma 3.28 (`lem:weak-parity`, `L2677`), Theorem 3.29 (`thm:tseitin-tiny-shift`, `L2729`), Corollary 3.30 (`cor:tiny-shift-separation`, `L2759`), Remark 3.31 (`rem:tseitin-not-all-eps`, `L2767`).
  - Section 5 (`\section{Conclusion and open problems}\label{sec:conclusion}`, `L3845`), Open Problem 3 (`L3873–3880`).
- **Quantifiers, Hypotheses, and Honest Scope:**
  - Definition of $\Sigma\Pi\Sigma\text{-}\mathsf{AMC}^\epsilon$ and $\mathrm{rk}^\otimes_+(\chi(\mathsf{TS}_G) - \epsilon\chi(1))$ matches `def:SHAMC` (`L749–754`), `lem:pm-rank-one` (`L890`), and `lem:autosml` (`L984–994`) verbatim.
  - Theorem 1 holds for every simple, connected, bridgeless, $d$-regular graph ($d \ge 3$) with edge expansion $h > 0$, girth $g > 4/h$, odd total Tseitin charge, $n \ge 17{,}408/\bar{h}^4$ ($\bar{h} = \min\{h, 2\}$), and every $\epsilon \in (0, 1]$, yielding $2^{\Omega(n)}$ size down to $\epsilon = 2^{-c_1 n}$ on constant-degree expanders (Corollary 1).
  - Theorem 2A holds for every $s \ge 2$ and $|\theta| \le 4^{-(s-2)}$ with rank $\le s^2$; Theorem 2B yields size $\le 2^{d-1}|V|\max\{1, \mathrm{cw}(G)^2\} = O(n^3)$ for $d = O(1)$ and $0 < \epsilon \le \min\{1, 4^{-(\mathrm{cw}(G)-2)}\}$, pinpointing the Tseitin threshold at $\epsilon = 2^{-\Theta(n)}$.
  - Theorem 3 gives $\mathrm{rk}^\otimes_+(1 + \theta\prod_{i=1}^s z_i) \ge \frac{|\theta|}{1+|\theta|}2^s$ and $\ge s+1$ ($s \ge 3, \theta \ne 0$), and both `TARGET.md` and `PROOF.md` honestly disclose that closing the $s+1$ vs. $s^2$ gap in the secondary clause of Open Problem 3 remains open.

---

## 2. Independent Exact Verification

1. **Author's `verify.py`:**
   Ran `.venv/bin/python -u targets/part-2611.01055-tseitin-threshold/verify.py`: exited `0`, printed `PASS` across Suites 1–5.
2. **Independent Exact Script (`notes/indep_check_check-2.py`):**
   Written using pure `int`, `Fraction`, and exact cyclotomic polynomial arithmetic $\mathbb{Q}[X]/(\Phi_{2\ell}(X))$ (zero floats):
   - `test_strata_and_poly_profile`: Exhaustively verified Lemma 1.1 defect strata counts and Lemma 2.1 polynomial profiles $P_R(k)$ (plus $P_R(0) \in \{0, 1\}$ and $2^{-\rho}$ bound) on $K_4$ and $Q_3$.
   - `test_petersen_pruning_cutcost`: Exhaustively verified exact edge expansion $h = 1$ and Lemma 1.3 pruning & cut-cost inequalities across all $2^{15} = 32{,}768$ edge subsets $F \subseteq E$ of the Petersen graph.
   - `test_lagrange_and_thm1_bounds`: Verified exact Lemma 2.2 Lagrange extrapolation weights for $t^0, \dots, t^D$, $L_1(w)$ bounds, Theorem 1 exponent inequality $\sqrt{BD} < \frac{\bar{h}}{4}D$ and $e^2 < 8$ at $n = \lceil 17{,}408/\bar{h}^4 \rceil$, and witness nonpositivity on low-cut subcubes of $C_6 \square K_2$.
   - `test_chebyshev_weak_parity_and_thm2b`: Verified Lemma 3.1, Lemma 3.2, and Theorem 2A at $|\theta| = 4^{-(s-2)}$ in $\mathbb{Q}[X]/(\Phi_{2\ell}(X))$ for $s = 2, 3, 4, 5$, plus an explicit rational rank-1 decomposition of $T^{1/16}$ on $K_4$ verified over all $64$ assignments.
   - `test_theorem3_gram_matrix`: Verified exact $(s+1) \times (s+1)$ diagonal Gram orthogonality on explicit rational Chebyshev decompositions for $s = 3, 4$.
   Ran `.venv/bin/python -u targets/part-2611.01055-tseitin-threshold/notes/indep_check_check-2.py`: exited `0`, printed `PASS`.
