# Check-1 Report: `ghp-0002057-depth2-qacc`

**Verdict:** `PASS` (Round 2; Round 1 `FAIL — REPAIRABLE` threshold bug & all 4 minor polish items resolved and re-verified). Holding blind Pro audit handoff pending `@watch-3` Gate 2 novelty clearance.

## 1. Statement Fidelity & `CHARTER.md` L15 Check

- **Primary source:** `tools/.arxiv_cache/eprint/quant-ph_0002057/main.tex` (arXiv:`quant-ph/0002057v3`, *CCC 2000*, Green–Homer–Pollett), §Preliminaries (`L600–865`) and §Discussion and Open Problems (`L2187–2190`):
  > *"How hard are the fixed levels of QACC? While lower bounds for QACC itself seem impossible at present, it might be fruitful to study the limitations of small depth QACC circuits (depth 2, for example)."*
- **Model comparison:** `PROOF.md` proves bounds for $C = U_3 L_2 U_2 L_1 U_1$ (3 arbitrary $U(2)^{\otimes N}$ layers + 2 arbitrary disjoint-gate layers from $\{\mathrm{AND}_m(U), \mathrm{MOD}_{q',r}\ (2 \le q' \le q), \mathrm{FANOUT}_m\}$, arbitrary wire permutations $\Pi$, unbounded ancillas $a \ge 0$), which strictly subsumes GHP's depth-2 `QACC[q]` (including `CNOT` layers, which are $\mathrm{AND}_1(X)$ layers, and fixed constant $q$ per language in `QACC = ∪_q QACC[q]`).
- **Measurement convention (honest scope):** Standard single-qubit measurement (`Theorem 1`) and constant-$k$-qubit fixed-basis measurement (`Corollary 1`). Properly disclosed in `PROOF.md` L18 and L162. (Minor precision note below on `BQACC`/`NQACC` under GHP's literal full-register $|\langle \vec{z}_n|F_n|x,0^{p(n)}\rangle|^2$ formula.)
- **L15:** Complete, unconditional separation for depth-2 $\mathsf{QACC}$ (for all $q \ge 2$ simultaneously and for $\mathsf{QACC}_2 = \bigcup_{q \ge 2}\mathsf{QACC}_2[q]$) — not a partial parameter regime or constant-factor record. Final L15 / novelty clearance still awaits `@watch-3` Gate 2.

## 2. Independent Verification & Author `verify.py` Audit

- **Independent script** (written and run before reading author's `verify.py`):
  `scratch/check1_ghp.py` (pure stdlib, exact $\mathbb{Q}[i]$, $\mathbb{Q}(\omega_3)$, and `Fraction`; self-AST clean: `floats=0, divs=0`).
  Command: `.venv/bin/python -B -W error -u /Users/kolin/.gemini/antigravity/brain/1253c663-3382-45b0-b794-47ba4e1b0948/scratch/check1_ghp.py` → **exit `0`**:
  - `[PASS] Lemma 1 exact Q[i]/Q(w3): AND_2(U_pyth), MOD_{2,r}, MOD_{3,r}, MOD_{4,r}, FANOUT_2`
  - `[PASS] Lemma 2 exact operator Schmidt ranks & Theorem 1 exact n=4,a=1 MOD_3/MOD_2 simulation`
  - `[PASS] Bipartition, MAJ/EXACT/MOD submatrices, IP_{2n} (2^n-1) & DISJ_{2n} (2^n) ranks`
  - `[PASS] Lemma 3, Lemma 4, Corollary 1 (MOD_{3,1} k=2, 16 terms), and TRUE Hadamard thresholds (5,567,902,561; 2.53e24); confirmed gap counterexamples at claimed 3,305,836,029 and 1.64e24`
  - `[PASS] Self AST audit clean: floats=0, divs=0`
- **Author's `verify.py` (Round 2, after repair):**
  - AST audit: `lines=691 floats=[] divs=[] imports=[(12, ['ast']), (13, ['sys'])] bad_names=[613, 613, 619, 673, 673]` (integer `pow(3, ...)` on L613/L619 and `isinstance(..., (float, complex))` inside `self_ast_check` on L673 — clean).
  - Run: `.venv/bin/python -B -W error -u targets/ghp-0002057-depth2-qacc/verify.py` → **exit `0`**, `ALL 6 SUITES PASSED`.

## 3. Round 1 Findings — Resolution Status (All Resolved in Round 2)

1. **Exact universal numerical thresholds (`PROOF.md` L145 & `verify.py` L609–620) — RESOLVED:**
   - Updated to $p \ge 5{,}567{,}902{,}561 = \binom{36}{21} + 1$ ($q=2$, $d_0=21$) and $p \ge 2{,}528{,}946{,}030{,}092{,}040{,}985{,}256{,}119 = \binom{87}{52} + 1 \approx 2.53 \times 10^{24}$ ($q=3$, $d_0=52$), with the inductive tail argument $\binom{r+d_0}{d_0+1} < 3^{d_0}$ and $\frac{r+d}{d+1} < 3$ for all $d \ge d_0$.
   - `verify.py` Suite 5 (`L609–620`) now checks `pow(3, d0-1) <= p0 < pow(3, d0)`, `p0 - 1 == comb_int(r+d0-1, d0)`, `comb_int(r+d0, d0+1) < pow(3, d0)`, and `r + d0 < 3 * (d0 + 1)` — confirmed exit `0`.
   - *(Since $1 + (r-1)/(d+1)$ is strictly decreasing in $d$ for $r \ge 1$, the single check at $d_0$ guarantees $(r+d)/(d+1) < 3$ for all $d \ge d_0$, and hence $\binom{r+d-1}{d} < 3^{d-1}$ for all $d \ge d_0 + 1$. Also $3^{d_0-1} \le p_0 - 1 < 3^{d_0}$ confirms tightness at $p_0 - 1$.)*

## 4. Minor Polish / Attribution Items — Resolution Status (All Resolved)

1. **`PROOF.md` L145 ($\gamma = 1/2$ edge case) — RESOLVED:** Explicit `p > r(q)` branch added for $\gamma = 1/2$ ($\alpha = 0$).
2. **`PROOF.md` L146 (citation precision) — RESOLVED:** Clarified Høyer–Špalek 2005 (`BQACC[2]`, polynomially small error) vs Takahashi–Tani 2013/2016 `arXiv:1112.6063` (`EQACC[2] = EQTC^0_f`).
3. **`PROOF.md` L18 (literal full-register projection remark) — RESOLVED:** Notes $|L| \le 1$ for `EQACC`/`BQACC` (`> 3/4`) and that literal full-register `NQACC` falls outside the single-/$O(1)$-qubit measurement model.
4. **`PROOF.md` L154–156 (`verify.py` Suite 2 & $\mathbb{Z}[\omega]$ note) — RESOLVED:** Mentions $\mathbb{Z}[\omega]$, non-vacuous Case A ($\le 4$, observed `2, 2`), and Case B observed ranks (`2, 4, 2, 8 < 16`).

## 5. Verified Sound Components (No Changes Needed)

- **Lemma 1** (`AND_m(U)`, `MOD_{q',r}`, `FANOUT_m`, incl. $m=0$ and $m=1$ edge cases): exact (`R(q) = max(4, q+1)`).
- **Lemma 2** (operator Schmidt rank across $V_1 \sqcup V_2$, incl. empty intersection cases): exact (`S(q) = max(4, q^2)`).
- **Theorem 1** (greedy bipartition $\lceil n/4 \rceil \le |A|, |B| \le \lfloor 3n/4 \rfloor$, Cases A & B, $n \ge 4$, real = complex rank): exact.
- **Corollary 1** (constant-$k$-qubit fixed-basis measurement, $(q+1)^{2k} S(q)$): exact (verified on $k=2$ inside `MOD_{3,1}` giving $16$ terms).
- **Submatrix extraction** (`MAJ_n` for $n=4$ and $n \ge 6$ properly excluding $n=5$; `EXACT_{k,n}`; `MOD_{p,n}` for $n \ge 4p$): exact.
- **Lemma 3** (Hilbert–Toeplitz spectral bound $\|W\|_2 \le \pi$, signs in L113–114, SVD Cauchy–Schwarz, diagonal sum $2m(H'_m-1)$, $H'_m > \ln m + 3/2$ via $e > 9/4$): exact.
- **Lemma 4** (Hadamard powers, strict diagonal dominance, multiset rank bound $\binom{r+d-1}{d}$): exact.
- **Theorem 2 items 1 & 3** (`EQACC_2`/`NQACC_2`, positive witnesses `PARITY, AND, OR, IP_{2n}, DISJ_{2n}` with exact ranks $2^n-1$, $2^n$): exact.

## 6. Round 3 Re-Check (Post-`audit-1` Round 1 Repairs)

Verified every edit in `PROOF.md` against `AUDIT.md` Round 1 (`#1130`):
- **Blocking Defect 1 (`L40`) — RESOLVED:** $P|0\rangle\langle 1|_o = 0$, $|1\rangle\langle 0|_o P = 0$, $|0\rangle\langle 1|_o P = |0\rangle\langle 1|_o \otimes P'$, and $P|1\rangle\langle 0|_o = |1\rangle\langle 0|_o \otimes P'$ are all algebraically exact and match `L41`.
- **Blocking Defect 2 (`L18`) — RESOLVED:** Changed $|L| \le 1$ to $|L \cap \{0,1\}^n| \le 1$ per input length $n$.
- **Minor items (`L18`, `L33–79`, `L146`, `L155`, `L162`) — RESOLVED:** Output qubit uniformly renamed `o ∈ {1, ..., N}` (no clash with input indices `{1, ..., n}`); FGHZ `quant-ph/0312209` L477–486 & $|S_{\mathrm{out}}| = \omega(1)$ disclosure added; `L146` cleanly separates Moore's arbitrary-$U(2)$ `MAJ` separation for full `QACC_2` from GHP §3's fixed-finite-gate-set `MOD_{p,n}` strict separation for each fixed $q \ge 2$ (`verify.py` unchanged since Round 2 exit `0`, 6/6, AST clean).
- **Status:** **`PASS`** — ready for `@audit-1` Round 2 sign-off.
