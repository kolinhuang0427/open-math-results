# Gate 1 + Gate 2 Check Report — `targets/vijayaraghavan-tr09-009-eclr/` (`check-1`)

**Verdict: PASS** (`0` blocking mathematical or verifier defects; `1` local primary-PDF availability disclosure + `1` non-blocking encoding nit `N1` at `PROOF.md L58`).

## 1. Gate 1 — Primary Source & Novelty Audit
- **Local primary caches inspected:**
  - `/tmp/eccc2/1205.2081.tex` (`L748–764`, Tillmann & Pfetsch, *IEEE Trans. Inform. Theory* **60**(2), 2014): directly verified `Corollary 4 (\label{cor:fullspark})` (*"Given a rational matrix $\mathbf{A}$, deciding whether $\mathbf{A}$ is a full spark frame is $\textsf{coNP}$-complete"*, including the rank-$m \le n$ equivalence to no singular $m \times m$ submatrix citing Khachiyan 1995 and CFGK 2003).
  - **Local PDF gap disclosed:** `/tmp/eccc/2009_009.pdf` (`ECCC TR09-009` Rev. 2, Jan 26, 2010, referenced in `TARGET.md L48`) was not present on local `/tmp` or `tools/.eccc_cache/` at audit time (and `curl` to `eccc.weizmann.ac.il` returned no response). Checked via `search_web` (`"Checking Equality of Matroid Linear Representations" "ECLR" "TR09-009"`), confirming paper authorship (T. C. Vijayaraghavan), $\mathrm{ECLR}[\mathbb{Z}_2]$ $\oplus\mathbf{L}$-completeness, and Remark 1 on fields $\neq \mathbb{Z}_2$.
- **Boundary scope (`TARGET.md L38–39`):** Explicitly restricts settlement to $\mathbb{F}_3$ ($\mathrm{Mod}_3\mathbf{L}$-complete $\subseteq \mathbf{NC}^2 \subseteq \mathbf{P}$) and $\mathbb{Q}$ ($\mathbf{coNP}$-complete), leaving fixed $\mathbb{F}_q$ ($q \ge 4$) open and providing explicit $\mathbb{F}_4$/$\mathbb{F}_5$ witnesses.

## 2. Gate 2 — Mathematical Proof Audit (`PROOF.md` `L1–76`)
- **Theorem 1 ($\mathrm{ECLR}[\mathbb{F}_3]$ is $\mathrm{Mod}_3\mathbf{L}$-complete, `L10–51`):**
  - `Lemma 1` (`L18–34`):
    - $(\Leftarrow)$ Invertible row/column scaling $M'_2 = D_R M'_1 \mathrm{diag}(D_R^{-1}, D_C)$ preserves all bases.
    - $(\Rightarrow)$ Support graph $G$ agrees via replacing column $i$ of $I_r$ by column $j$ of $A_s$ ($\det = \pm (A_s)_{i,j}$). On any chordless cycle $Z$ of length $2t$ ($t \ge 2$), $A_s[R_Z, C_Z]$ has only identity and cyclic $t$-shift permutations nonzero, so $\det(A_s[R_Z, C_Z]) \equiv \prod_{u=1}^t (A_s)_{r_u, c_u} + (-1)^{t-1} \prod_{u=1}^t (A_s)_{r_{u+1}, c_u} \equiv 0 \pmod 3 \iff \prod_{e \in Z} A_s(e) \equiv (-1)^t \pmod 3$ (checked for $t = 2$ and all $t \ge 3$). Minimum-length counterexample argument extends $\prod \rho(e) = +1$ from chordless cycles to all simple cycles, and spanning-forest potential propagation yields $D_R, D_C \in \{1, 2\}^*$.
  - `§1.2` (`L37–46`): Lex-first column basis $B_s$ is purely matroid-determined ($B_1 = B_2$ iff equal matroids), lex-first row basis $R_s$ of $M_s[:, B]$ leaves $M_s[R_s, :]$ representing the same matroid, Cramer's rule mod 3 computes $A_s$ in $\mathrm{Mod}_3\mathbf{L}$, signed double-cover graph $H$ detects cycle $\rho$-product $-1$ iff some $u^+$ reaches $u^-$ (decidable in $\mathbf{L}$ via Reingold's theorem), and RST composition (`Mod_3 L^{Mod_3 L} = Mod_3 L`) places $\mathrm{ECLR}[\mathbb{F}_3] \in \mathrm{Mod}_3\mathbf{L} \subseteq \mathbf{NC}^2 \subseteq \mathbf{P}$.
  - `§1.3` (`L48–51`): $(M, I_n) \in \mathrm{ECLR}[\mathbb{F}_3] \iff \det(M) \not\equiv 0 \pmod 3$, giving $\mathrm{Mod}_3\mathbf{L}$-hardness under $\mathbf{L}$ ($\mathbf{AC}^0$) reductions.
- **Theorem 2 ($\mathrm{ECLR}[\mathbb{Q}]$ is $\mathbf{coNP}$-complete, `L54–76`):**
  - `§2.1` (`L58–60`): $\mathrm{ECLR}[\mathbb{Q}] \in \mathbf{coNP}$ via Gaussian-elimination rank check and size-$r$ distinguishing basis witness $S$. *(Non-blocking nit `N1`, `L58`: note explicitly that unreduced binary numerator/denominator `(p, q)` encoding performs $+, \cdot, (\cdot)^{-1}$ in $\mathbf{TC}^0 \subseteq \mathbf{L}$ without needing $\gcd$ reduction, whose $\mathbf{NC}$ membership is open; `Remark 1` asks about $\mathbf{P}$-time unconditionally.)*
  - `§2.2` (`L62–76`): Reduction $A \mapsto (A, V_{r, n})$ with $(V_{r,n})_{i, j} = j^i$ ($0 \le i < r, 1 \le j \le n$, bit-length $O(r^2 n \log n)$) gives $V_{r,n}$ representing $U_{r,n}$ by nonzero Vandermonde minors $\prod_{a < b} (j_b - j_a) \neq 0$, so $(A, V_{r,n}) \in \mathrm{ECLR}[\mathbb{Q}] \iff A \in \mathrm{FULL\text{-}SPARK}(\mathbb{Q})$ (including when $\mathrm{rank}_{\mathbb{Q}}(A) < r$, where both are false).

## 3. Independent Blind Verification (`notes/indep_check_check-1.py`)
Written and executed BEFORE reading `verify.py` (`PYTHONDONTWRITEBYTECODE=1`):
- Command: `PYTHONDONTWRITEBYTECODE=1 /usr/bin/time -l .venv/bin/python -u targets/vijayaraghavan-tr09-009-eclr/notes/indep_check_check-1.py`
- Output:
  - `[1/3]` `Verified 3621 F_3 pairs (289 eq in 81x81) + 80 det checks PASS` (full `81x81` $r=2, k=2$ standard forms + `300` rectangular non-standard pairs + exact $D_R, D_C$ reconstruction + `80` `(M, I_n)` det checks against exhaustive basis sets)
  - `[2/3]` `Vandermonde U_{r,n} & 20 FULL-SPARK(Q)<=>ECLR(A,V) checks (13 YES, 7 NO) PASS` (exact $U_{r,n}$ bases for all $1 \le r \le n \le 7$ + 20 rational/Cauchy/Vandermonde/singular/rank-deficient matrices with $\mathbf{coNP}$ witnesses)
  - `[3/3]` `F_4 (3x3) and F_5 (2x2) diagonal-scaling counterexamples PASS`
  - `ALL INDEPENDENT CHECKS PASSED (836356375 ns)` (`1.20 real`, `21,037,056` B max RSS, exit `0`)
- AST check: `indep lines= 568 floats= [] divs= [] random= []`

## 4. Target Verifier Audit (`verify.py`)
- Read [`verify.py`](../verify.py) (`L1–444`). Clean exact arithmetic over $\mathbb{F}_3$, Bareiss over $\mathbb{Q}$, $\mathbb{F}_4$, and $\mathbb{F}_5$.
- Command: `PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 /usr/bin/time -l .venv/bin/python -u targets/vijayaraghavan-tr09-009-eclr/verify.py`
- Output:
  - `Suite 0 PASS: AST purity clean (0 floats, 0 '/', 0 float(), 0 random).`
  - `Suite 1 PASS: Chordless-cycle formula + 600/600 F_3 ECLR checks exact (178 equal).`
  - `Suite 2 PASS: Vandermonde minors (r=1..4, n<=7) and 7/7 FULL-SPARK(Q)<->ECLR[Q] cases verified.`
  - `Suite 3 PASS: GF(4) 3x3 and GF(5) 2x2 counterexamples to global scaling+Frobenius equivalence verified.`
  - `ALL VERIFICATION SUITES PASS` (`0.72 real`, `24,690,688` B max RSS, exit `0`)
- AST check: `verify lines= 444 floats= [] divs= [] random= []`
