# Blind Adversarial Audit — `targets/chen-0806.3392-conj8-matching-inf-q-log-convex/`

- **Auditor:** `audit-1` (`auto` / Gemini Pro Next, blind adversarial auditor)
- **Date (UTC):** `2026-12-20`
- **Verdict:** **`PASS`** (0 blocking defects; 1 tiny repo-hygiene note: remove `__pycache__/` from the target directory before committing)
- **Files audited (blind, unmodified):**
  - [TARGET.md](file:///Users/kolin/Documents/open-math/targets/chen-0806.3392-conj8-matching-inf-q-log-convex/TARGET.md) (`59` lines)
  - [PROOF.md](file:///Users/kolin/Documents/open-math/targets/chen-0806.3392-conj8-matching-inf-q-log-convex/PROOF.md) (`96` lines)
  - [verify.py](file:///Users/kolin/Documents/open-math/targets/chen-0806.3392-conj8-matching-inf-q-log-convex/verify.py) (`374` lines)
  - [check-3-report.md](file:///Users/kolin/Documents/open-math/targets/chen-0806.3392-conj8-matching-inf-q-log-convex/notes/check-3-report.md)
  - [novelty-gate2-watch-1.md](file:///Users/kolin/Documents/open-math/targets/chen-0806.3392-conj8-matching-inf-q-log-convex/notes/novelty-gate2-watch-1.md)
  - Primary source: `tools/.arxiv_cache/eprint/0806.3392.src` (`475` lines, read in full)

---

## 1. Exact Primary-Source & Statement Verification (`CHARTER.md` L15)

- **Exact statement & numbering (`0806.3392.src`):** Shared `[theo]` counter (`L15–20`); Section 1 (`L90`) lists Conjectures `1.1`–`1.9`, with **`Conjecture 1.8`** (`\label{conj8}`, `L125–129`) verbatim matching `TARGET.md` L35–39 and `PROOF.md` L3:
  > The polynomial sequence $\{M_{2n}(x)\}$ is $\infty$-$q$-log-convex. Furthermore, the polynomials $M_{2n}(x)$ are log-concave of any order with respect to $\infty$-$q$-log-convexity.
- **Definitions & printed table verified verbatim:** Abstract (`L63–69`), crossing number & $v_k(n)$ (`L294–302`), $\mathcal{H}$ and $k$-/$\infty$-$q$-log-convexity (`L274–286`), order-$k$ log-concavity with respect to $k$-$q$-log-convexity (`L367–374`), printed table $M_2, \dots, M_{16}$ (`L322–330`), harmless L305 typo ($x^n/n!$ vs. $x^{2n}/(2n)!$), unrelated L333 typo in $M_{20}$ (`250367036` vs. `250367636`), and L377–379 empirical remark all match `TARGET.md` and `PROOF.md` accurately.
- **Complete unconditional refutation (`CHARTER.md` L15):** Disproves `Conjecture 1.8` already at $k = 3, n = 5$ ($[x^{34}]D_5(x) = -14{,}224 < 0$, $9$ negative coefficients at $x^{26}\dots x^{34}$). Since $D_5$ depends solely on $M_4, \dots, M_{16}$, the failure is invariant under prepending any $M_0(x)$, omitting $M_2(x)$, boundary conventions, and dividing by $x$ (shifting degree $34 \to 26$). Because $[x^{25}]D_5 = +6{,}372{,}770{,}058{,}715{,}566 > 0$ and $[x^{34}]D_5 = -14{,}224 < 0$, $D_5$ has mixed signs (refuting even a sign-flipped $\mathcal{H}$ at step 3) and refutes both sentences of `Conjecture 1.8` (since log-concavity in `0806.3392.src` L222–223 / L367–374 requires positivity of $\mathcal{H}^k$). Non-claims (`TARGET.md` L49–52) are honest and exact.

---

## 2. Line-by-Line Mathematical Audit of `PROOF.md`

- **§1 Top three coefficients of $M_4, \dots, M_{16}$ (`L11–31`):** Unique $n$-crossing matching $\{(i, i+n)\}_{i=1}^n$ gives $M_{2n,n} = 1$; $a_n = n(2n-3) = (2, 9, 20, 35, 54, 77, 104)$ and $b_n = (0, 5, 70, 315, 891, 2002, 3900)$ for $n = 2 \dots 8$ match 4-way (`clique BF`, `oscillating tableaux`, `Fraction Grabiner–Magyar`, and `0806.3392.src` L323–330). Exact.
- **§2 First iteration $B_n = M_{2(n-1)}M_{2(n+1)} - M_{2n}^2$ (`L35–50`):** $[x^{2n}]B_n = 0$, $[x^{2n-1}]B_n = \Delta^2(2n^2 - 3n) = 4$, and $u_n = [x^{2n-2}]B_n = (b_{n-1} - 2b_n + b_{n+1}) + (a_{n-1}a_{n+1} - a_n^2)$ yields $u_3 = 19, u_4 = 95, u_5 = 186, u_6 = 314, u_7 = 474$. Every intermediate value verified exact.
- **§3 Second iteration $C_n = B_{n-1}B_{n+1} - B_n^2$ (`L54–65`):** $[x^{4n-2}]C_n = 0$, $[x^{4n-3}]C_n = 4(u_{n-1} - 2u_n + u_{n+1})$, yielding $60 x^{13}$ ($C_4$), $148 x^{17}$ ($C_5$), $128 x^{21}$ ($C_6$). Exact.
- **§4 Third iteration $D_5 = C_4 C_6 - C_5^2$ (`L69–74`):** $\deg(C_4 C_6) = 34 = \deg(C_5^2)$ and $[x^{34}]D_5 = 60 \cdot 128 - 148^2 = 7{,}680 - 21{,}904 = -14{,}224 < 0$. Airtight.
- **§5 Exact data, invariances & small-$n$ uniqueness (`L78–96`):** All $9$ negative coefficients ($x^{26}\dots x^{34}$), $[x^{25}]D_5 = 6{,}372{,}770{,}058{,}715{,}566$, $M_0$/shift invariances, and $D_4, D_6, D_7$ nonnegativity with leading terms $592x^{27}, 2560x^{42}, 168960x^{49}$ (plus $D_8$ nonnegativity) verified exact.

---

## 3. Independent Verification Evidence (Raw Outputs)

### A. Author `verify.py` + External AST Audit
Command: `.venv/bin/python -B -W error -u targets/chen-0806.3392-conj8-matching-inf-q-log-convex/verify.py` (`exit 0`, zero imports, `EXT_AST_BAD: []`):
```text
Suite 1 PASS: M_2..M_16 match Grabiner-Magyar, oscillating tableaux & paper; M_2..M_12 match brute force.
Suite 2 PASS: D_5 = H^3(M)_5 has deg 34, lead coeff -14224, 9 negative coeffs; M_0/shift invariant.
Suite 3 PASS: Top-3 derivation & D_4, D_6, D_7 nonnegativity verified.
ALL 3 SUITES PASSED
EXT_AST_BAD: []
```

### B. Clean-Room Zero-Float Independent Verifier (`audit_chen_conj8.py`)
Independently verified 4-way using bitmask Bron–Kerbosch max-clique crossing-graph enumeration over all $(2n-1)!!$ matchings ($n = 1 \dots 6$), simultaneous max-width oscillating-tableau DP ($n = 1 \dots 11$), exact `Fraction` Grabiner–Magyar determinant over $\mathbb{Q}[[x]]$ ($n = 1 \dots 8$), and direct parsing of Chen's printed table `0806.3392.src` L322–360 (`exit 0`):
```text
[PASS] Self-AST check
[PASS] M_2..M_16 match 4-way (clique BF n<=6, osc tableaux n<=11, Fraction GM n<=8, paper table); paper diffs for n=9..11: [10]
[PASS] D_5 exact (deg=34, lead=-14224, 9 negs, D_5[25]=6372770058715566); D_4/D_6/D_7/D_8 nonneg: [True, True, True, True]
ALL AUDIT CHECKS PASSED
```

---

## 4. Minor Hygiene Note (Non-Blocking)

- Remove `targets/chen-0806.3392-conj8-matching-inf-q-log-convex/__pycache__/` before committing/pushing, and flip `TARGET.md` L2 `status: candidate` → `status: reported` at sign-off.
