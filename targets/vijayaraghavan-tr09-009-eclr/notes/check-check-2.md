# Gate 1+2 Independent Verification Report (`check-2`) — `vijayaraghavan-tr09-009-eclr`

**Verdict:** **PASS** (`0` blocking defects; `1` minor citation-numbering nit `N1` + `1` local-cache path note).

## 1. Gate 1 Primary-Source & Novelty Audit
- **Local novelty (`isitsolved_watch.py` & `novelty_grep.py`):**
  - `tools/isitsolved_watch.py query "TR09-009" "ECLR"` returned `counts={}` for both queries.
  - `tools/novelty_grep.py "TR09-009" "ECLR" "Vijayaraghavan" "vijayaraghavan-tr09" --max-total 30` returned `0` prior target/solution hits across `2,544` files.
- **Primary source `ECCC TR09-009` Rev. 2 (`25` pages, `26th January 2010`):**
  - Note: [`TARGET.md`](file:///Users/kolinhuang/Documents/open-math/targets/vijayaraghavan-tr09-009-eclr/TARGET.md#L48) cites `/tmp/eccc/2009_009.pdf`, which was absent on disk; independently fetched and verified `tools/.eccc_cache/TR09-009-r2.pdf` (`25` pages).
  - Verified pp. 1–7 verbatim against [`TARGET.md`](file:///Users/kolinhuang/Documents/open-math/targets/vijayaraghavan-tr09-009-eclr/TARGET.md) and [`PROOF.md`](file:///Users/kolinhuang/Documents/open-math/targets/vijayaraghavan-tr09-009-eclr/PROOF.md): `Corollary 2.7`, `Open problem` (p. 3), `Theorem 3.1`, `Theorem 3.3`, `Remark 1` (p. 6), `Theorem 3.4`, `§3.3` (p. 7), and `Lemma 2.5` / Rechardt–Stockmeyer–Toda `[8]` `Theorem 2.11` ($\mathrm{Mod}_p\mathbf{L}^{\mathrm{Mod}_p\mathbf{L}} = \mathrm{Mod}_p\mathbf{L}$).
- **Primary source `arXiv:1205.2081` (`tools/.arxiv_cache/eprint/1205.2081_tex/main.tex`):**
  - **Nit `N1` (Non-blocking, [`PROOF.md`](file:///Users/kolinhuang/Documents/open-math/targets/vijayaraghavan-tr09-009-eclr/PROOF.md#L65)):** [`PROOF.md`](file:///Users/kolinhuang/Documents/open-math/targets/vijayaraghavan-tr09-009-eclr/PROOF.md#L65) cites `Tillmann–Pfetsch (2014 / arXiv:1205.2081, Corollary 4)`, whereas in the unpacked `arXiv:1205.2081` LaTeX source (`main.tex` `L748–764`), `\label{cor:fullspark}` ("Given a rational matrix $\mathbf{A}$, deciding whether $\mathbf{A}$ is a full spark frame is $\mathbf{coNP}$-complete") is **Corollary 3** (`cor:sparkNP` is Corollary 1 at `L644`, `cor:sparkP0` is Corollary 2 at `L712`), and its proof (`L752–764`) explicitly cites Khachiyan (1995, `[K95]`) and CFGK (2003, `[CFGK03, Proposition 4]`).
- **Mathematical audit of [`PROOF.md`](file:///Users/kolinhuang/Documents/open-math/targets/vijayaraghavan-tr09-009-eclr/PROOF.md#L1-L76):**
  - **Theorem 1 ($\mathrm{ECLR}[\mathbb{F}_3]$ is $\mathrm{Mod}_3\mathbf{L}$-complete):** `Lemma 1` (chordless $2t$-cycle Leibniz expansion $\det(A_s[R_Z, C_Z]) \equiv \prod (A_s)_{r_u,c_u} + (-1)^{t-1} \prod (A_s)_{r_{u+1},c_u} \pmod 3$, vanishing iff $\prod_{e \in Z} A_s(e) \equiv (-1)^t \pmod 3$, chord-splitting minimality $(\prod_{C_1} \rho)(\prod_{C_2} \rho) = -1$, and spanning-forest scaling potentials $D_R, D_C$) is airtight. The 4-step deterministic reduction (`rank`, lex-first column basis $B$, lex-first row basis $R_s$ of $M_s[:, B]$, Cramer extraction of $A_s$, support equality, and Reingold `[16]` reachability on the signed double-cover $H$) cleanly handles $r = 0$, dependent rows, and all-zero/loop columns inside a constant-depth $\mathrm{Mod}_3\mathbf{L}$ oracle hierarchy (`[4]`, `[8]`). Matching $\mathrm{Mod}_3\mathbf{L}$-hardness via $M \mapsto (M, I_n)$ (`TR09-009 Theorem 3.4`) is exact.
  - **Theorem 2 ($\mathrm{ECLR}[\mathbb{Q}]$ is $\mathbf{coNP}$-complete):** Arithmetic normalization (`TR09-009` p. 3) in $\mathbf{TC}^0 \subseteq \mathbf{L}$, rank-mismatch / $r=0$ handling, and size-$r$ subset certificate (`Corollary 2.7`) give $\mathbf{coNP}$ membership. The integer Vandermonde construction $(V_{r,n})_{i,j} = j^i$ ($O(r^2 n \log n)$ bits in $\mathbf{TC}^0 \subseteq \mathbf{L}$) gives $(A, V_{r,n}) \in \mathrm{ECLR}[\mathbb{Q}] \iff A \in \mathrm{FULL\text{-}SPARK}(\mathbb{Q})$ cleanly.

## 2. Independent Blind Verification (`notes/indep_check_check-2.py`)
Written and executed from scratch **before** reading [`verify.py`](file:///Users/kolinhuang/Documents/open-math/targets/vijayaraghavan-tr09-009-eclr/verify.py):
- File: [`notes/indep_check_check-2.py`](file:///Users/kolinhuang/Documents/open-math/targets/vijayaraghavan-tr09-009-eclr/notes/indep_check_check-2.py) (`1,058` lines).
- Command: `/usr/bin/time -l env PYTHONDONTWRITEBYTECODE=1 .venv/bin/python -u targets/vijayaraghavan-tr09-009-eclr/notes/indep_check_check-2.py`
- Output: `INDEP_CHECK_2_VIJAYARAGHAVAN_TR09_009_PASS (2112 ms)`, `exit 0`, `2.33 real`, `23,330,816` B maximum resident set size (`~22.25 MB`).
- AST audit: `{'floats': [], 'divs': [], 'float_calls': [], 'random': []}` (zero floats, zero `/` or `//`, zero `float()`, zero `random`).
- Coverage:
  - `[Test 1]` Exhaustive `2x2` over $\mathbb{F}_3$ (`6,561` pairs, `497` equivalent) and all `15,625` same-support `2x3` $\mathbb{F}_3$ pairs verifying exact 4-way equivalence (all-$2^n$-subset matroid equality $\iff$ signed double-cover $\iff D_R A_1 D_C \iff$ chordless-cycle criterion), plus `346` induced-cycle Leibniz determinants (`3x3` & `4x4`) and chord-splitting checks.
  - `[Test 2]` Exact `PROOF.md §1.2` 4-step pipeline (Cramer mod 3 + lex bases + double-cover) on `400` non-standard $\mathbb{F}_3$ matrix pairs (`201` YES, `199` NO, including rank-$0$, loop columns, and extra dependent rows) matched all-$2^n$-subset brute force, plus `281` $(M, I_n)$ determinant checks (`81` exhaustive `2x2` + `200` `3x3`/`4x4`).
  - `[Test 3]` `247` integer Bareiss Vandermonde minor & full-$2^n$ $U_{r,n}$ rank checks (`1 <= r <= n <= 7`) over exact `fractions.Fraction`, `25` `FULL-SPARK(Q) <=> ECLR(A, V_{r,n})` checks (`13` YES, `12` NO with explicit `Corollary 2.7` size-$r$ witnesses where $r_1 = r_2$), plus rank-$0$ and unequal-rank $\mathbb{Q}$ cases.
  - `[Test 4]` Explicit boundary witnesses over $|\mathbb{F}| \ge 4$: `GF(5)` `2x2` ($U_{2,4}$ non-scaling), `GF(4)` `2x2` (non-scaling), and two `GF(4)` `3x3` pairs failing **both** diagonal scaling and Frobenius $x \mapsto x^2$.

## 3. Target Verifier Audit (`verify.py`)
Read in full (`444` lines) only after `indep_check_check-2.py` passed:
- Command: `/usr/bin/time -l env PYTHONDONTWRITEBYTECODE=1 .venv/bin/python -u targets/vijayaraghavan-tr09-009-eclr/verify.py`
- Output:
  - `Suite 0 PASS: AST purity clean (0 floats, 0 '/', 0 float(), 0 random).`
  - `Suite 1 PASS: Chordless-cycle formula + 600/600 F_3 ECLR checks exact (178 equal).`
  - `Suite 2 PASS: Vandermonde minors (r=1..4, n<=7) and 7/7 FULL-SPARK(Q)<->ECLR[Q] cases verified.`
  - `Suite 3 PASS: GF(4) 3x3 and GF(5) 2x2 counterexamples to global scaling+Frobenius equivalence verified.`
  - `ALL VERIFICATION SUITES PASS` (`exit 0`, `0.41 real`, `24,838,144` B maximum resident set size, `~23.69 MB`).
- Independent AST audit of [`verify.py`](file:///Users/kolinhuang/Documents/open-math/targets/vijayaraghavan-tr09-009-eclr/verify.py): `{'floats': [], 'divs': [], 'floordivs': [274], 'float_calls': [], 'random': []}` (line `274` is exact Bareiss integer division `m[r][c] = num // prev` immediately guarded by `assert num % prev == 0` at line `273`).
