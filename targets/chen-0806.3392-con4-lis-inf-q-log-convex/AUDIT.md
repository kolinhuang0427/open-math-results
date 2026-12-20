# Blind Adversarial Audit — `targets/chen-0806.3392-con4-lis-inf-q-log-convex/`

- **Auditor:** `audit-1` (`auto` / Gemini Pro Next, blind adversarial auditor)
- **Date (UTC):** `2026-12-20`
- **Verdict:** **`PASS`** (0 blocking defects, 0 minor defects)
- **Files audited (blind, unmodified):**
  - [TARGET.md](file:///Users/kolin/Documents/open-math/targets/chen-0806.3392-con4-lis-inf-q-log-convex/TARGET.md) (`58` lines)
  - [PROOF.md](file:///Users/kolin/Documents/open-math/targets/chen-0806.3392-con4-lis-inf-q-log-convex/PROOF.md) (`112` lines)
  - [verify.py](file:///Users/kolin/Documents/open-math/targets/chen-0806.3392-con4-lis-inf-q-log-convex/verify.py) (`264` lines)
  - [check-2-report.md](file:///Users/kolin/Documents/open-math/targets/chen-0806.3392-con4-lis-inf-q-log-convex/notes/check-2-report.md)
  - [novelty-gate2-watch-3.md](file:///Users/kolin/Documents/open-math/targets/chen-0806.3392-con4-lis-inf-q-log-convex/notes/novelty-gate2-watch-3.md)
  - Primary source: `tools/.arxiv_cache/eprint/0806.3392.src` (`475` lines, read in full after latin-1→UTF-8 transcode)

---

## 1. Exact Primary-Source & Statement Verification (`CHARTER.md` L15)

- **Exact numbering & verbatim statement (`0806.3392.src`):**
  - Shared counter `\newtheorem{theo}{Theorem}[section]` (`L15`) with `\newtheorem{conj}[theo]{Conjecture}` (`L20`); Section 1 (`\section{The Conjectures}`, `L90`) contains `1.1` (`L96`), `1.2` (`L100`), `1.3` (`L104`), **`1.4` (`\label{con4}`, `L108–110`)**: *"The polynomial sequence $\{P_n(x)\}$ is $\infty$-$q$-log-convex."*
  - Abstract definition of $P_n(x)$ (`L63–69`), printed table $P_1(x), \dots, P_8(x)$ (`L171–178`), definition of $\mathcal{H}$ (`B_i(q) := A_{i-1}(q)A_{i+1}(q) - A_i(q)^2`), $k$-$q$-log-convexity, and $\infty$-$q$-log-convexity (`L274–286`), and the $1 \le n \le 16$ empirical remark (`L288–292`) all match `TARGET.md` verbatim (including `TARGET.md` L13 citing `L63–69`).
- **Complete unconditional refutation (`CHARTER.md` L15):**
  - Disproves `Conjecture 1.4` already at $k = 3, n = 5$: $D_5(x) = (\mathcal{H}^3\{P_n\})_5(x)$ has degree $34$ and leading coefficient $[x^{34}] D_5(x) = -32 < 0$ (and $8$ negative coefficients total at $x^{27}, \dots, x^{34}$).
  - Completely invariant under prepending any $P_0(x)$ (since $D_5$ depends solely on $P_2, \dots, P_8$), under endpoint boundary conventions, and (up to shifting degree $34 \to 26$) under dividing each $P_n(x)$ by $x$. Moreover, since $[x^{26}] D_5 = +13{,}282{,}714{,}407 > 0$ and $[x^{34}] D_5 = -32 < 0$, $D_5(x)$ has mixed signs, ruling out even any sign-flipped convention at step 3.
  - Non-claims (`TARGET.md` L43–47) are honest and exact.

---

## 2. Line-by-Line Mathematical Audit of `PROOF.md`

- **§1 Top three coefficients of $P_2, \dots, P_8$ (`L11–46`):** RSK + Schensted gives $P_{n,k} = \sum_{\lambda \vdash n, \lambda_1 = k} (f^\lambda)^2$. Direct hook-length counts verified: $P_{n,n} = 1$, $a_n = P_{n,n-1} = (f^{(n-1,1)})^2 = (n-1)^2$ ($n \ge 2$), $b_2 = 0$, $b_3 = 1$, and for $n \ge 4$, $f^{(n-2,2)} = \frac{n(n-3)}{2}$ and $f^{(n-2,1,1)} = \frac{(n-1)(n-2)}{2}$, giving $b_n = \bigl(\frac{n(n-3)}{2}\bigr)^2 + \bigl(\frac{(n-1)(n-2)}{2}\bigr)^2$. All table entries for $n = 2 \dots 8$ match `0806.3392.src` L172–178 verbatim.
- **§2 First iteration $B_n = P_{n-1}P_{n+1} - P_n^2$ (`L50–65`):** $[x^{2n}]B_n = 0$, $[x^{2n-1}]B_n = (n-2)^2 + n^2 - 2(n-1)^2 = 2$, and $u_n = [x^{2n-2}]B_n = (b_{n-1} - 2b_n + b_{n+1}) - 2(n-1)^2 + 1$. Direct arithmetic yields $u_3 = 4, u_4 = 19, u_5 = 41, u_6 = 71, u_7 = 109$. Exact.
- **§3 Second iteration $C_n = B_{n-1}B_{n+1} - B_n^2$ (`L69–80`):** $[x^{4n-2}]C_n = 0$, $[x^{4n-3}]C_n = 2(u_{n-1} - 2u_n + u_{n+1})$, yielding leading terms $14x^{13}$ ($C_4$), $16x^{17}$ ($C_5$), $16x^{21}$ ($C_6$). Exact.
- **§4 Third iteration $D_5 = C_4 C_6 - C_5^2$ (`L84–89`):** $\deg(C_4 C_6) = 34 = \deg(C_5^2)$, and $[x^{34}]D_5 = 14\cdot 16 - 16^2 = 224 - 256 = -32 < 0$. Airtight.
- **§5 Exact data & structural remarks (`L93–112`):** All $8$ negative coefficients of $D_5$ (`27..34`), $[x^{26}]D_5 = 13{,}282{,}714{,}407$, $P_0$/shift invariance, $B_6$ log-concavity failure (`2018^2 - 207*23373 = -765887`), and the quartic identity $q(n) = \frac{1}{2}((n^2-3n+1)^2+1)$ (`q(3)=1=b_3`, `q(2)=1≠0=b_2`, giving $u_n = 4n^2 - 14n + 11$ for $n \ge 4$ [hence all $n \ge 5$] and $u_3 = 4 = 5 - 1$) verified algebraically and programmatically.

---

## 3. Independent Verification Evidence (Raw Outputs)

### A. Author `verify.py` + External AST Audit
Command: `.venv/bin/python -B -W error -u targets/chen-0806.3392-con4-lis-inf-q-log-convex/verify.py` (`exit 0`, zero imports, `EXT_AST_BAD: []`, no `__pycache__/`):
```text
Suite 1 PASS: P_1..P_8 match hook-length & paper table; P_1..P_7 match brute-force S_n.
Suite 2 PASS: D_5 = H^3(P)_5 has deg 34, lead coeff -32, 8 negative coeffs; P_0/shift invariant.
Suite 3 PASS: Closed-form top-3 derivation & B_6 log-concavity remark verified.
ALL 3 SUITES PASSED
EXT_AST_BAD: []
```

### B. Clean-Room Zero-Float Independent Verifier (`audit_chen0806.py`)
Independently parsed all $18$ printed polynomials $P_1, \dots, P_{18}$ from `0806.3392.src` L171–217 and verified exact agreement with independent RSK hook-length for $n = 1 \dots 12, 14 \dots 16, 18$ (incidentally catching two unrelated typesetting typos in Chen's printed table at $P_{13}$ and $P_{17}$, whose coefficients do not sum to $13!$ and $17!$, while $P_1, \dots, P_{12}$ are exact) and brute-force $\mathfrak{S}_n$ enumeration for $n = 1 \dots 7$; computed $\mathcal{H}^1, \mathcal{H}^2, \mathcal{H}^3$ across all exact $P_1, \dots, P_{18}$ (confirming $B_2 \dots B_{17} \ge_x 0$, $C_3 \dots C_{16} \ge_x 0$, and $n = 5$ is the unique negative $D_n$ among $n = 4 \dots 15$); and cross-checked both invariance tests and the ancillary $B_6$ and $M_{2n}$ remarks (`exit 0`):
```text
[PASS] Self-AST check
[PASS] P_1..P_18 exact via RSK hook-length (matches paper table for n=1..12,14..16,18; P_1..P_7 match S_n brute force)
[PASS] D_5 exact (deg=34, lead=-32, 8 negs, D_5[26]=13282714407); negative D_n for n=4..15: [(5, 34, -32, 8)]
[PASS] Ancillary remarks verified: B_6 LC=-765887, [x^34](H^3 M)_5=-14224
ALL AUDIT CHECKS PASSED
```

- Note for coordinator sign-off: `TARGET.md` L2 currently has `status: candidate` (flip to `status: reported` at sign-off).
