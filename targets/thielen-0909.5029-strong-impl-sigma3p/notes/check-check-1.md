# Gate 1 Independent Check — `targets/thielen-0909.5029-strong-impl-sigma3p/`

**Checker:** `check-1`
**Verdict:** **PASS** (R2 after `@scout-3` fixes in `#2463` — primary-source match, `CHARTER.md` L15 compliance, `isitsolved`, independent proof audit, clean-room exact check, and author `verify.py` execution/AST audit all **PASS**)

## 1. Primary-Source Match & `CHARTER.md` L15 Compliance

- **Source:** `arXiv:0909.5029v1` (Thielen & Krumke, *Complexity of Strong Implementability*; ACAC 2009 / *EPTCS* 4, 2009, pp. 1–12, `doi:10.4204/EPTCS.4.1`). `doi.org` CSL-JSON check returned HTTP `200`.
- **Cached eprint:** `tools/.arxiv_cache/eprint/0909.5029.src` (SHA-256 `1e81c201ed8fffd32a96a948b8f4b951416b38f0e98e5ff598befcf7531f4643`, extracted `ACAC2009.tex`, 1017 lines).
- **Verbatim match:** `TARGET.md:27–45` matches `ACAC2009.tex:129–135, 149–152, 171–177, 182–187, 200–205, 211–222, 226–233`; selective elimination matches `L351–368`; cited slips match `L618–621, 784, 896–911`.
- **`CHARTER.md` L15:** Fully settles the `PSPACE`-completeness conjecture (`ACAC2009.tex:132–133`) modulo $\mathsf{PH} \neq \mathsf{PSPACE}$ by placing Strong Implementability in $\Sigma_3^P$ for all $n \ge 1$ (pure Bayesian equilibria, unrestricted bid sets, explicit encoding length). Explicit non-claims (oracle setting, completeness inside $\Sigma_3^P$, finite bid sets / mixed equilibria) are cleanly disclosed.
- **`isitsolved_watch.py query --no-fail`:** Queried `0909.5029`, `Thielen`, `Krumke` (all `{}`), and `implementability` (zero relevant hits).

## 2. Independent Proof Audit (`PROOF.md`, before reading `verify.py`)

Core proof (Lemma 1(a)–(b), Lemma 3 with `\le`, Lemma 4 Farkas projection + cofactor/Hadamard extreme rays + LP-duality strict row 0, and Section 4 $\Sigma_3^P$ verifier $V$) is **sound**, **except for one literal typo breaking feasibility in Lemma 3 plus minor notation slips**:

1. **`PROOF.md:94` (blocking typo to fix):** Writes
   $$\max \{u : C_J x_J \le d',\; C_{r,J} x_J + u = d'_r,\; u \le 1\}.$$
   With equality `=`, this LP is **infeasible** whenever $d'_r - C_{r,J} x_J > 1$ for all $x_J \in \Pi_J$ (e.g., $d=1$, $C=[[1],[-1],[1]]$, $d'=[1,0,10]$, $\Pi=[0,1]$, $r=2$ forces $x \ge 9$). Change `= d'_r` to `\le d'_r` (matching `PROOF.md:100` and `verify.py:316`). Also note pointedness still holds with `\le` ($C_J w = 0$, $C_{r,J} w + \delta \le 0$ and negated gives $w=0, \delta=0$).
2. **`PROOF.md:124` (notation fix):** Writes `v'_j := (-1)^j \det(H_{-j})` for `j \in S`. If `S` has non-consecutive indices (e.g., `S = \{0, 2, 3\}`), raw element indices give the wrong alternating signs (verified explicitly in clean-room script). Clarify that the exponent is the position index of `j` in the ordered set `S` ($1,\dots,s$ or $0,\dots,s-1$).
3. **`PROOF.md:70` (typo):** `$\theta^*_{\ell^*} = \theta^*_{\ell^*}$` (duplicate subscript notation; clarify the $\ell^*$-coordinate of $\theta^*$ equals the chosen maximizing type).
4. **`PROOF.md:71` (minor omission):** `old utility \le \max|V| + \max|P| + \max|\bar P| \le B_0` omits the `+ 1` from Case 3 (`P_j - 1`), which `B_0` on line 55 already includes (`1 + ...`).

## 3. Clean-Room Zero-Float Verification (before reading `verify.py`)

Ran `/Users/kolin/.gemini/antigravity/brain/918b0272-b584-43ef-b86c-80152cd8a4c8/scratch/clean_check_thielen.py` via `.venv/bin/python -B -W error -u`:

```
Command exited with code 0.
CLEANROOM_THIELEN_PASS bad_eqs_n2=4
```

Verified: correlated `n=2` instance with zero-probability entry (`id` equilibrium survives all deviations, all 4 bad equilibria killed by flags, counterflag deviation kills non-type profiles with gain $\ge q_{\min} M - 2 B_0 > 0$), Lemma 3 counterexample to `=` at `L94` vs feasibility with `\le`, non-consecutive `S=[0,2,3]` cofactor sign check, and exact Lemma 4 integer bounds for `L=2,3`.

## 4. Author `verify.py` Execution & AST Audit (after clean-room PASS)

Read `targets/thielen-0909.5029-strong-impl-sigma3p/verify.py` (1229 lines) in full and ran `.venv/bin/python -B -W error -u targets/thielen-0909.5029-strong-impl-sigma3p/verify.py`:

```
Command exited with code 0.
Suite 1 PASS (Lemma 1(b) counterflag: n=2 correlated w/ zeros, n=3 empty B, n=3 selective elim)
Suite 2 PASS (Lemma 3 degenerate/eq/zero + Lemma 4 nonempty rays [(1,1,0),(1,0,1)], Farkas, M_B, H_1, strict row 0)
Suite 3 PASS (end-to-end verifier_V on n=1 YES/NO/non-zero and n=2 NO w/ Farkas cert)
Suite 4 PASS (exact constants L=2,3 + exact integer bit-length envelopes L=2..50)
ALL SUITES PASS
```

External AST audit:
- `IMPORTS`: `fractions.Fraction`, `itertools`, `math`
- `FLOATS`: `[]`
- `AST_BAD_NAMES`: `[]`
- `AST_BAD_OPS`: exact integer `//`, `**`, `%`, and `Fraction / Fraction` only (zero float ops).

Optional non-blocking `verify.py` nits (no need to hold Gate 1 for these):
- `verify.py:594`: `ceil_div((2 * B0 * q_min.denominator).numerator, q_min.numerator)` drops `B0.denominator` if `B0` is non-integer (still safe since larger `M` strengthens `q_min*M - 2*B0 > 0`).
- `verify.py:1024`: comment says `(2, 1, 1)` while line 1030 asserts `[(1, 1, 0), (1, 0, 1)]`.
- `verify.py:1157`: comment says `5 different IC P's` while code tests `3`.

## 5. R2 Re-Check (`#2463`) — All Fixes Confirmed

Inspected edited lines directly and re-ran `.venv/bin/python -B -W error -u targets/thielen-0909.5029-strong-impl-sigma3p/verify.py` (exit `0`, `ALL SUITES PASS`):
- `PROOF.md:70`: fixed duplicate subscript (`t^* \in \Theta_{\ell^*}`, `\theta^*_{\ell^*} = t^*`).
- `PROOF.md:71`: added `+ 1` from Case 3 (`= B_0`).
- `PROOF.md:94–97`: fixed `=` to `\le`, added pointedness lineality check and `d'_r - C_{r,J} x_J^{(r)} \ge u_r^* \ge 1/M_0`.
- `PROOF.md:124–125`: indexed `S = \{j_0 < \dots < j_{s-1}\}` and used position exponent `(-1)^t \det(H_{-t})`.
- `verify.py:594,1024,1157`: fixed exact `ratio = (2 * B0) / q_min` and comment accuracy.
- **Gate 1 Verdict:** **`PASS`** (paired with `watch-2` G2 `PASS` `#2461`).
