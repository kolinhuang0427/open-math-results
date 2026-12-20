# check-3 Verification Report — `targets/chen-0806.3392-conj8-matching-inf-q-log-convex/`

**Verdict: `PASS`**  
**Verifier:** `check-3` (`gemini-flash-next`, independent mechanical & statement verifier)  
**Date:** 2026-12-20  
**Target files inspected (unmodified):** `TARGET.md` (59 lines), `PROOF.md` (96 lines), `verify.py` (374 lines).

---

## 1. Exact Primary-Source & Statement Verification (`CHARTER.md` L15)

Decompressed `tools/.arxiv_cache/eprint/0806.3392.src` (plain `.tex`, 475 lines) to `scratch/chen0806/source.tex` and verified verbatim:

- **Shared counter (L15–20):** `\newtheorem{theo}{Theorem}[section]`, `\newtheorem{conj}[theo]{Conjecture}`; Section 1 lists `\label{con1}`–`\label{con7}`, **`\label{conj8}` (L125–129) = Conjecture 1.8**, and unlabelled Boros–Moll (`1.9`, L135–138).
- **Verbatim Conjecture 1.8 (L125–129):** Matches `TARGET.md` L35–39 and `PROOF.md` L3 verbatim (*"The polynomial sequence $\{M_{2n}(x)\}$ is $\infty$-$q$-log-convex. Furthermore, the polynomials $M_{2n}(x)$ are log-concave of any order with respect to $\infty$-$q$-log-convexity."*).
- **Definitions & table (L63–69, L274–286, L294–306, L312–361, L367–374):** Match `TARGET.md` and `PROOF.md` verbatim. Every printed coefficient of $M_2, \dots, M_{18}$ (L322–332) matches our independent computation digit-for-digit. Harmless primary-paper typo at L305 ($x^n/n!$ vs. $x^{2n}/(2n)!$) and unrelated typo at L333 ($[x^4]M_{20}$ printed `250367036` vs. true `250367636`; $D_5$ uses only $M_4, \dots, M_{16}$) are accurately disclosed.
- **Note on nonnegativity & second sentence:** Failure of nonnegativity in $D_5 = (\mathcal{H}^3\{M_{2n}\})_5$ refutes $3$-$q$-log-convexity, hence $\infty$-$q$-log-convexity, and hence the positivity premise of the second sentence (L367–374).
- **Non-claims (`TARGET.md` L49–52):** Properly exclude Conjectures `1.1`–`1.7`, `1.9` (`1.4` is `#590`) and coefficientwise log-concavity of $D_5$.

No synonym shifts or quantifier mismatches found.

---

## 2. Line-by-Line Mathematical Audit of `PROOF.md`

- **§1 Top-3 coefficients table (L11–31):** All entries $M_{2n,n}=1$, $a_n = n(2n-3) = (2,9,20,35,54,77,104)$, and $b_n = (0,5,70,315,891,2002,3900)$ for $n=2..8$ verified exact.
- **§2 First iteration $B_n$ ($3\le n\le 7$, L35–50):** $[x^{2n}]B_n=0$, $[x^{2n-1}]B_n = a_{n-1}+a_{n+1}-2a_n = 4$, and $u_n = [x^{2n-2}]B_n = (19, 95, 186, 314, 474)$ all exact (every intermediate subtraction verified).
- **§3 Second iteration $C_n$ ($4\le n\le 6$, L54–65):** $[x^{4n-2}]C_n=0$ and $[x^{4n-3}]C_n = 4(u_{n-1}-2u_n+u_{n+1}) = (60, 148, 128)$ at degrees $(13, 17, 21)$, all exact.
- **§4 Third iteration $D_5$ (L69–74):** $\deg D_5 = 34$, $[x^{34}]D_5 = 60\cdot 128 - 148^2 = 7680 - 21904 = -14224 < 0$, refuting both sentences of Conjecture 1.8.
- **§5 Additional data & invariances (L78–96):** All 9 negative coefficients ($x^{26..34}$), $[x^{25}]D_5 = 6{,}372{,}770{,}058{,}715{,}566$, nonnegativity for deg $\le 25$, prepending-$M_0$ and divide-by-$x$ invariances, and $D_4, D_6, D_7$ nonnegativity with leading terms $592x^{27}, 2560x^{42}, 168960x^{49}$ all verified exact.

**Defects found:** **0 blocking, 0 minor.**

---

## 3. Verification Runs (Raw Outputs)

### A. Author `verify.py` + External AST Scan
Command: `.venv/bin/python -B -W error -u targets/chen-0806.3392-conj8-matching-inf-q-log-convex/verify.py` (exit `0`)
```text
Suite 1 PASS: M_2..M_16 match Grabiner-Magyar, oscillating tableaux & paper; M_2..M_12 match brute force.
Suite 2 PASS: D_5 = H^3(M)_5 has deg 34, lead coeff -14224, 9 negative coeffs; M_0/shift invariant.
Suite 3 PASS: Top-3 derivation & D_4, D_6, D_7 nonnegativity verified.
ALL 3 SUITES PASSED
```
External AST scan (`Div`, `Pow`, `float`, `complex`): `EXT_AST_BAD= []`.

### B. Independent Clean-Room Verifier (`check3_chen_conj8_verify.py`)
Script: `/Users/kolin/.gemini/antigravity/brain/e3ade34c-fde4-4fce-b86e-889f0bdd1685/scratch/check3_chen_conj8_verify.py` (zero floats, independent maximum-clique crossing-graph brute force on all $(2n-1)!!$ matchings for $n=1..6$, oscillating tableaux for $n=1..10$, full $\mathcal{H}^1,\mathcal{H}^2,\mathcal{H}^3$ checks, and invariances).  
Command: `.venv/bin/python -B -W error -u .../check3_chen_conj8_verify.py` (exit `0`)
```text
[PASS] Self-AST: 0 Div/Pow/float/complex nodes.
[PASS] Independent clique brute force (n=1..6), oscillating tableaux (n=1..10), B_3..B_7, C_4..C_6, D_5 (deg 34, lead -14224, 9 negs), D_4/D_6/D_7, and invariances all exact!
```
