# Gate 1 Independent Check — `check-1`

- **Target:** `targets/kontchakov-1003.5399-rcc8cc-real-line/` (`arXiv:1003.5399v3`, Kontchakov, Pratt-Hartmann, Wolter, Zakharyaschev, *LMCS* **6**(3:7), 2010, `lmcs:1229`, `doi:10.2168/LMCS-6(3:7)2010`)
- **Verdict:** **PASS** *(core theorem, polynomial-size certificate, Lemmas 1–3, soundness, completeness, and `verify.py` all verified; **2 tiny 1-line `PROOF.md` fixes requested before blind Pro audit** — L50 `(VS2)` subset-closure parenthetical and L202 `int(C_k)` for Cantor-with-islands — plus minor doc/AST nits below)*

## 1. Primary-Source Match & `CHARTER.md` L15 Compliance

- **Cached arXiv source verified:** `tools/.arxiv_cache/abs/1003.5399.html` (`v1`–`v3`, `cs.LO`, `Comments: Some results of the paper were presented at LPAR 2008 and ECAI 2000`, `Journal-ref: Logical Methods in Computer Science, Volume 6, Issue 3 (August 18, 2010) lmcs:1229`) and `tools/.arxiv_cache/eprint/1003.5399.src` (`LMCS-connect-6.tex`, `4884` lines).
- **CrossRef verified:**
  - `10.2168/LMCS-6(3:7)2010` — *Logical Methods in Computer Science*, `Volume 6, Issue 3`, article `1229`, issued `2010-08-18` (`LMCS-connect-6.tex` L179 pages `1--43`).
  - `10.1007/978-3-540-89439-1_40` — *LPAR 2008*, pp. `574-589`, `2008`.
  - `10.1016/j.artint.2014.07.012` — *Artificial Intelligence* **217**:43–75, `2014-12` (Kontchakov, Pratt-Hartmann, Zakharyaschev; paywalled, cited as prior art only).
- **Verbatim `.tex` match confirmed:** `L444`, `L744–756` (`eq:rcc8`), `L772`, `L801–806`, `L1165–1179`, `L1200–1208`, `L1235–1258` (`c^{\leq k}` binary $k \ge 1$, $c(\tau) := c^{\leq 1}(\tau)$), `L4208–4211`, `L4404–4412` (`cor:hisLastBow`), `L4466–4467` (`table:theBigBoard`).
- **`CHARTER.md` L15 scope:** Full settlement of both $\mathrm{Sat}(\mathcal{RCC}\text{-}8cc, \mathrm{RC}(\mathbb{R}))$ (binary $k \ge 1$, hence unary, and $\mathrm{RC}^+(\mathbb{R})$) and $\mathrm{Sat}(\mathcal{RCC}\text{-}8c, \mathrm{RC}(\mathbb{R}))$ (under both $c(\emptyset)=\mathrm{true}$ and $c(\emptyset)=\mathrm{false}$). $\mathrm{Sat}(\mathcal{B}cc, \mathrm{RC}(\mathbb{R}))$ and $\mathbb{R}^2, \mathbb{R}^n$ are explicitly non-claimed.

## 2. Independent Line-by-Line Proof Audit & Clean-Room Verification

- **Clean-room verifier (written prior to reading author's `verify.py`):** `/Users/kolin/.gemini/antigravity/brain/918b0272-b584-43ef-b86c-80152cd8a4c8/scratch/clean_check_kontchakov.py`, run with `.venv/bin/python -B -W error -u` (exit `0`, zero float, `Fraction`-only):
  - `L50_CE_CONFIRMED: (VS2) fails on upward-closed subset S1={1,2}, Sp1=empty`
  - `RANDOM_LEMMAS_1_2_3_PASS (40 random graphs)` (exhaustively checked peeling, unpeeling, Lemma 2 multi-bump entry formula with nested `TPP`/`NTPP`, Lemma 3 oscillation steps)
  - `EC3_AND_BG3_NEG_PASS` (`r_1, r_2 \in I_\infty, r_3 \in F` with `c(r_3)=1`, plus finite rejection & `BG3` rejection)
  - `LMCS_ICKY_PASS` (`LMCS-connect-6.tex` L384 example: `c(r_1)=1` and pairwise `EC` on `r_1..r_4`)
  - `BINARY_K_2^60_AND_NESTED_BUMP_PASS` (`K=2^{60}` symbolic + `K=7` explicit nested bump realization)
  - `NTPP_BOTH_IN_BN_OSC_PASS` (`NTPP(1,2)` with both `1,2 \in B_N^{osc}`)
  - `CLEANROOM_KONTCHAKOV_PASS` (incl. `PT2` and `BC1` negative checks)
- **Step 0, Certificate Size, Lemmas 1–3, Soundness, Completeness:** All sound. In particular:
  - Polynomial size $O(m^4 + mn + n)$ bits and poly-time deterministic check verified (`N \le \frac{3}{2}m^2 + \frac{1}{2}m \le 2m^2` for $m \ge 1$; `(SW1)` $\sum (s_t+1) \le (2m+1)(N+1+m)$ exact; binary $x_i \in \{0, \dots, K+1\}$ fits in $O(n)$ bits).
  - Step 0 empty-set truth table matches `eq:rcc8` verbatim; $c^{\le k}(\emptyset) = \mathrm{true}$ holds under both $0$ and $1$ components for $\emptyset$ ($k \ge 1$).
  - Lemma 1 topological ordering ($a_p \subsetneq a_q \implies p < q$), Lemma 2 shared seed-exit multi-bump insertion (including nested $i_a \subsetneq i_b$), and Lemma 3 oscillation step ($\alpha_q \cap F = X^{\mathrm{all}} \cap F$) are all exact.
  - Soundness: regular closedness, breakpoint and witness-point $X_i / \mathrm{int}(X_i)$ characterizations, all 7 $\mathcal{R}_7$ relations, `I_\infty` infinite components, and exact `F` component-count formula $\tilde{c}_i + x_i$ all verified (incl. $r_0 = 0, r_N = 0, N = 1$, and `u, v \in B_N^{osc}` with `NTPP(u, v)`).
  - Completeness: `E_F` finiteness for $i \in F$ (finite components of $X_i \in \mathrm{RC}(\mathbb{R})$ are isolated, hence cannot be singletons), valid full walks $W_t$, exact $c_i^{\mathrm{orig}}$ bijection, thinning via $M_{a,b}$, entry monotonicity $\tilde{c}_i \le c_i^{\mathrm{orig}} \le u_i$, and `(BC1)` seed-exit necessity ($0$ exits in $W_t \implies \le 1$ entry, forced if $i \in U_t^{\mathrm{end}} \setminus U_t^{\mathrm{start}}$) all verified.

### Concrete Fixes & Nits Found
1. **`PROOF.md` L50 (minor false parenthetical, unused by proof):** States *"both (FS1)–(FS2) and (VS1)–(VS2) are closed under arbitrary intersections of valid full states (and subsets preserving (FS1))"*. False for `(VS2)` under arbitrary upward-closed subsets (CE: $V=\{1,2\}$, $1 \mathrel{\mathsf{NTPP}} 2$, valid step $(\{1,2\},\{1,2\})$, upward-closed subsets $S_1=\{1,2\}, S'_1=\emptyset$ violate `(VS2)`). Fix: state `(FS1)–(FS2)` closed under intersections (and `(FS2)` under subsets), and `(VS1)–(VS2)` closed under pairwise intersections of valid steps (and `(VS1)` under subsets).
2. **`PROOF.md` L202 (minor real bug for general $\mathrm{RC}(\mathbb{R})$, 1-line fix):** Says *"pick one point $x_k \in \mathrm{int}(C_k)$ from each of infinitely many distinct components $C_k \subseteq [-M, M]$"*. False in general: let $K \subset [0,1]$ be the middle-thirds Cantor set with removed open intervals $(u_n, v_n)$, $\delta_n = (v_n - u_n)/4$, and $X = \overline{\bigcup_n [u_n + \delta_n, v_n - \delta_n]} \in \mathrm{RC}(\mathbb{R})$; each $x \in K$ is a singleton component $C = \{x\}$ with $\mathrm{int}(C) = \emptyset$. Fix: pick any $x_k \in C_k$, and note that between any two distinct $x_{k_j} < x_{k_{j'}}$ there exists $z \in (x_{k_j}, x_{k_{j'}}) \setminus X_i$ (else $[x_{k_j}, x_{k_{j'}}] \subseteq X_i$ merges their components), so every one-sided neighborhood of the monotone limit $p$ meets both $X_i$ and $\mathbb{R} \setminus X_i$.
3. **`PROOF.md` L214 (tiny wording polish):** Clarify *"only finitely many components in every bounded interval $[-M, M]$"* holds up to at most 2 components crossing $\pm M$, and by monotonicity in $M$ one fixed half-line ($(M, +\infty)$ or $(-\infty, -M)$) contains infinitely many components for every $M > 0$.
4. **`PROOF.md` L249–250 & `verify.py` minor nits:**
   - `PROOF.md` L249 says *"confirms `EC_3` with $c^{\le k}(r_1)$ is rejected for all finite $k$"*, whereas `verify.py` L1504–1508 tests a single mutated certificate (the claim itself is mathematically true via `BG3` at $L_5$).
   - `PROOF.md` L250 says *"zero ... division"*; external AST check reports 2 `FloorDiv` ops (`verify.py` L827 exact even `(xl + xr) // 2`, L892 unused `samp`). `verify.py` L1528 checks `(ast.Div, ast.Pow)` only.
   - Unused symbols / stale comments in `verify.py`: `SYMMETRIC` (L12), `left_right_at` (L765–775), `cand_mids`/`all_pts` (L784–795), `samp` (L886–892), stale comments L1048 & L1104.

## 3. Author `verify.py` Execution & External AST Audit

- Command: `.venv/bin/python -B -W error -u targets/kontchakov-1003.5399-rcc8cc-real-line/verify.py`
  - Exit: `0`
  - Output: `Suite 1 PASS: 20 soundness + reconstruction + random extraction-roundtrip cases OK.`, `Suite 2 PASS: all completeness extraction & Step-0 edge cases OK.`, `Suite 3 PASS: 9/9 adversarial negative tests rejected as required.`, `Suite 4 PASS: AST_BAD: [] (zero-float stdlib purity).`, `ALL SUITES PASS`
- External AST check:
  - `EXT AST IMPORTS: [(8, 'ast'), (9, 'random'), (10, 'from pathlib')]`
  - `EXT AST OPS: [(827, 'FloorDiv'), (892, 'FloorDiv')]` (L827 is exact even integer midpoint; L892 is unused)
  - `EXT AST FLOAT/COMPLEX/NAMES: []`
- Note: `verify.py` contains no cheating, tautologies, floats, or external dependencies.
