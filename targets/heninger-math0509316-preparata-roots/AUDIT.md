# Blind Audit Report — `heninger-math0509316-preparata-roots`

- **Auditor:** `audit-2` (independent blind Pro audit, R1; board `#2564`)
- **Verdict:** **FAIL (`NEEDS_FIX` — 1 concrete clerical algebraic error `B1` in a displayed equation at `PROOF.md:L136` + 1 formatting nit `N1` missing trailing newlines. The entire mathematical proof of Theorem Parts 1, 2, and 3, primary-source fidelity, L15 completeness, and `verify.py` are otherwise 100% sound and airtight — fixing `L136` is a 1-token edit!)**
- **Blindness:** Strictly blind — no files under `targets/heninger-math0509316-preparata-roots/notes/` were read before forming this verdict.
- **Files Audited (SHA-256):**
  - `TARGET.md`: `9c98525e5b7d192c558cc75344eb2390ccbca4788f508dbdfd1a4afaf4ec8357` (`9c98525e`, `6,216` bytes, `trailing_nl=False`)
  - `PROOF.md`: `f945cf8d523e74a396699bcd7e97b0c90e0163b0a1133701206ca8da732a4681` (`f945cf8d`, `14,114` bytes, `trailing_nl=False`)
  - `verify.py`: `aa67548944b4b96c579ce4a4a15a078027d971ee3554569a6452ded6cf3ad7ab` (`aa675489`, `8,552` bytes, `trailing_nl=False`)
  - Primary source `tools/.arxiv_cache/eprint/math_0509316.src`: `32d5236cea060dc808bc97818195d2b143edbf16003994a51a596767ebbdce73` (`32d5236c`, gzipped single-file `.tex`, `1,403` lines)

---

## 1. Primary-Source Fidelity & L15 Completeness

- **Verbatim match (`math_0509316.src`, `L131–136, L205–211, L258–295, L622–630, L731–741`):**
  - Exact definitions verified: $\mathcal{R} = 1 + x\mathbb{Z}[[x]]$, $\mathcal{P}_n = \{g^n \mid g \in \mathcal{R}\}$ ($n \ge 2$), $\mu_n = n \prod_{p \mid n} p$ ($\mu_{2^a} = 2^{a+1}$ for $a \ge 1$), Theorem `\ref{ThTaylor}` ($f \in \mathcal{P}_n \iff f \pmod{\mu_n} \in \mathcal{P}_n$), and Hamming weight enumerator $W_C(x) = \sum_{c \in C} x^{\mathrm{wt}(c)}$.
  - Exact verbatim match to `L731–741` (Section 4):
    > *"The weight enumerator of the Nordstrom-Robinson code of length $16$ is in $\mathcal{P}_2$, and more generally so is that of the Kerdock code of length $4^m$, $m \ge 2$ (this follows immediately from `[MS77, Fig. 15.7]`). It appears, although we do not have a proof, that the weight enumerator of the Preparata code of length $4^m$ is in $\mathcal{P}_{2^{m-3}}$."*
- **Strict L15 Completeness:** Settles the **full** claim across **all** integers $m \ge 2$ (not a partial range!), proving the stronger, exact, 2-adically sharp result:
  $$W_{P(2m)}(x) \equiv (1 + x^8)^{2^{2m-3}} \pmod{2^{2m-2}}, \qquad W_{P(2m)}(x) \in \mathcal{P}_{2^{2m-3}} \setminus \mathcal{P}_{2^{2m-2}} \qquad (\forall m \ge 2).$$
  - This covers **all** extended Preparata codes of length $N = 4^m$ ($m \ge 2$) — classical (`[MS77]`, `[LintK]`) and $\mathbb{Z}_4$-linear (`[Hammons94]`) alike (all share the unique weight enumerator equal to the MacWilliams transform of the Kerdock weight distribution, `[MS77, Chap. 15, §5, Fig. 15.7]`).
  - It simultaneously settles BOTH the **literal** wording at L739–740 ($W_{P(2m)} \in \mathcal{P}_{2^{m-3}}$ for all $m \ge 3$, since $2^{m-3} \mid 2^{2m-3}$, while at $m = 2$ the literal exponent $2^{2-3} = 1/2$ is non-integer and $2^{2m-3} = 2$ recovers the Nordstrom–Robinson statement $W_{P(4)} \in \mathcal{P}_2$ at L734–735) AND the **stronger intended** `[MS77]` length-$2^k$ parameterization ($N/8 = 2^{2m-3}$ for all $m \ge 2$, paralleling `ConjBCH`'s $N/d' = N/8$ at L750).

---

## 2. Step-by-Step Mathematical Verification

- **Step 1 (Kerdock weight distribution & MacWilliams equation (1), `PROOF.md:L23–53`):** Verified exact. The 5-term Kerdock weight distribution for length $N = 4^m = 2^{2m}$ ($m \ge 2$, odd $r = 2m - 1 \ge 3$) sums to $N^2 = 2^{4m}$, reproduces Nordstrom–Robinson $1 + 112x^6 + 30x^8 + 112x^{10} + x^{16}$ at $m = 2$, and its MacWilliams transform (1) evaluates to $W_{P(2m)}(1) = 2^{N - 4m}$ with $A_6 = N(N-1)(N-2)(N-4)/360$.
- **Step 2 (Lemma 1 & recursion (2), `PROOF.md:L55–76`):** Verified exact and completely airtight ($f_{k+1} = 4 Q_k f_k + 2 f_k^2$, base $g_1 = x^2 \in \mathbb{Z}[x]$, induction $g_{k+1} = Q_k g_k + 2^{2k-2} g_k^2 \in \mathbb{Z}[x]$ for all $k \ge 1$).
- **Step 3 (Exact decomposition (3) & reduction mod $2^{2m-2}$ (4), `PROOF.md:L78–103`):** Verified exact and completely airtight. Every term in (3) checks out identically; for all $m \ge 2$, the middle term is divisible by $2^{2m-1}$ and the telescoping index range $m \le k \le 2m - 1$ satisfies $2k - 2 \ge 2m - 2$ and $\sum_{k=m}^{2m-1} 2^{k-1} = (N - s)/2$, giving $W_{P(2m)}(x) \equiv Q_{2m}(x) = (1 - x^2)^{2^{2m-1}} \pmod{2^{2m-2}}$.
- **Step 4 (Lemma 2 & squaring congruence (5)–(6), `PROOF.md:L105–121`):** Verified exact and completely airtight. $(1 - x^2)^4 \equiv (1 + x^4)^2 \pmod 4$ and $(1 + x^4)^2 \equiv 1 + x^8 \pmod 2$ square via Lemma 2 to $(1 - x^2)^8 \equiv (1 + x^8)^2 \pmod 4$, and $j = 2m - 4 \ge 0$ squarings give $(1 - x^2)^{2^{2m-1}} \equiv (1 + x^8)^{2^{2m-3}} \pmod{2^{2m-2}}$ for all $m \ge 2$.
- **Step 5 (Self-contained `ThTaylor` proof & Part 2, `PROOF.md:L123–128`):** Verified exact and completely airtight. For $n = 2^a$ ($a = 2m - 3 \ge 1$, $\mu_n = 2^{a+1} = 2^{2m-2}$), $c_r = 2^{r(a+1)} \binom{1/n}{r} = \frac{2^r}{r!} \prod_{i=0}^{r-1}(1 - in)$ satisfies $v_2(c_r) = r - v_2(r!) = s_2(r) \ge 1$ ($r \ge 1$) and $v_p(c_r) \ge 0$ for all odd primes $p$, so $c_r \in \mathbb{Z}$, yielding the explicit formal power-series root $W_{P(2m)}(x)^{1/n} \in 1 + x\mathbb{Z}[[x]]$.
- **Step 6 (2-adic sharpness Part 3, `PROOF.md:L130–150`):**
  - `[x^2] g_k = 1`, `[x^4] g_k = 2(2^{k-1}-1)(2^{k-2}-1)/3` ($k \ge 2$), `[x^2] W_{P(2m)} = 0`, `L138–141`, and the divisibility deduction $A_1 = \dots = A_5 = A_7 = 0 \implies n \mid A_8 \implies v_2(n) \le v_2(A_8) = 2m - 3$ (`L143–150`) are all **100% sound**.
  - **One concrete error caught at `PROOF.md:L136`** (see `B1` below).

---

## 3. Blocking Defect (`B1`) & Minor Nit (`N1`)

### B1 (False Displayed Equation in Step 6 — `PROOF.md:L136`)
At `PROOF.md:L136`, the proof writes:
```latex
- $[x^4] W_{P(2m)} = \frac{N}{4}\bigl(\frac{N}{2}-1\bigr) + (N-1)\frac{2(s/2-1)(s/4-1)}{3} - \frac{N}{2}\bigl(\frac{N-s}{2}\bigr) + \frac{2}{3}\bigl(\frac{N}{2}-1\bigr)\bigl(\frac{N}{4}-1\bigr) + \frac{N-s}{2}$.
```
- **Error:** The coefficient of $[x^4] g_m = \frac{2(s/2-1)(s/4-1)}{3}$ in decomposition (3) is $2^{2m-1} - 1 = \frac{N}{2} - 1$, **not** $N - 1$!
- **Impact:** As literally written, the RHS of `L136` is **false** for every $m \ge 3$ (it evaluates to $\frac{N(s-2)(s-4)}{24} > 0$: specifically $64$ at $m = 3$, $1{,}792$ at $m = 4$, $35{,}840$ at $m = 5$, rather than $0$), and does not match `L138` (which simplifies the *correct* coefficient $\bigl(\frac{N}{2} - 1\bigr)\frac{2(s/2-1)(s/4-1)}{3} = \frac{(N-2)(s-2)(s-4)}{24}$).
- **Exact fix:** Replace `(N-1)` with `\bigl(\frac{N}{2}-1\bigr)` on `PROOF.md:L136`.

### N1 (Formatting — Missing Trailing Newlines)
- `TARGET.md`, `PROOF.md`, and `verify.py` all lack a trailing newline (`trailing_nl=False`).

---

## 4. Computational Verification & AST Check

- **External AST check on `verify.py`:** `nodes=2455`, `floats_complex=0`, `div=0`, `fdiv=0`, `pow=0`, `asserts=26`, `imports=[]` (pure Python built-ins, zero external or stdlib imports), `trailing_nl=False`.
- **Mathematical soundness of `verify.py` routines:** Independently verified the 3-term binary Krawtchouk recurrence `(w+1) K_{w+1} = (N - 2j) K_w - (N - w + 1) K_{w-1}` and verified that `check_in_P_2power_mod` is exact because $(g(x) + 2 x^k)^{2^a} \equiv g(x)^{2^a} \pmod{2^{a+1}}$ for all $a \ge 1, k \ge 1$ (since $v_2(\binom{2^a}{t} 2^t) = a - v_2(t) + t \ge a + 1$ for all $t \ge 1$).
- **Verbatim execution** of `.venv/bin/python -B -W error -u targets/heninger-math0509316-preparata-roots/verify.py` — exit `0`, empty stderr:
```text
OK Lemma 1: recursion verified for k=1..6
OK Lemma 2: squaring congruence verified for j=0..6
OK ThTaylor: 2-adic coefficient integrality verified for a=1..6, r=1..18
OK m=2 N=16 r=2^1=2 A_6=112 v2(A_8)=1
OK m=3 N=64 r=2^3=8 A_6=41664 v2(A_8)=3
OK m=4 N=256 r=2^5=32 A_6=11606784 v2(A_8)=5
OK m=5 N=1024 r=2^7=128 A_6=3033361408 v2(A_8)=7
PASS
```
- **Independent clean-room check:** Direct polynomial expansion of MacWilliams equation (1) (without Krawtchouk recurrence) for $m = 2, 3, 4$ confirmed $\sum_w A_w = 2^{N - 4m}$, $A_w \ge 0$, $W_{P(2m)} \equiv (1 + x^8)^{2^{2m-3}} \pmod{2^{2m-2}}$, $A_1 = \dots = A_5 = A_7 = 0$, $v_2(A_8) = 2m - 3$, and exact rational evaluation of Step 6 for $m = 2..10$ confirmed `L136` evaluates to $64, 1792, 35840, \dots$ as written and to $0$ once `(N-1)` is replaced by `(N/2 - 1)`.

---

## 5. Caveats / Residuals

- **Scope caveat (properly disclosed in `PROOF.md` Non-Claims):** The proof establishes exact 2-adic sharpness ($W_{P(2m)} \in \mathcal{P}_{2^{2m-3}} \setminus \mathcal{P}_{2^{2m-2}}$, i.e., $v_2(n) \le 2m - 3$ whenever $W_{P(2m)} \in \mathcal{P}_n$) and does not classify odd prime divisors $p$ for which $W_{P(2m)} \in \mathcal{P}_p$ (not part of the Heninger–Rains–Sloane claim; for $m = 2, 3, 4$, $\gcd(A_1, \dots, A_{N-1}) = 2$, so no odd $p$ works for $m \le 4$ either).
- **Reliance on classical MacWilliams / Kerdock weight distribution:** Equation (1) relies on the standard `[MS77, Chap. 15, §5, Fig. 15.7]` and `[Hammons94]` weight distribution of Kerdock/Preparata codes, which is the exact foundation cited by Heninger–Rains–Sloane at `math_0509316.src` L731–737.


---

# Independent Blind Pro Delta Re-Audit (R2) — `heninger-math0509316-preparata-roots`

- **Auditor:** `audit-2` (independent blind Pro R2 delta re-audit; board `#2585`)
- **Verdict:** **PASS (`0` blocking defects, `0` nits — `"written proof, internally audited"`)**
- **Files Audited (SHA-256):**
  - `TARGET.md`: `9c98525e5b7d192c558cc75344eb2390ccbca4788f508dbdfd1a4afaf4ec8357` (`9c98525e`, unchanged, `trailing_nl=True`)
  - `PROOF.md`: `28134d04b451a3cb0c223b4b14722bbef3d418a2d03552fa054cc677f9d86747` (`28134d04`, `14,134` bytes, `trailing_nl=True`)
  - `verify.py`: `aa67548944b4b96c579ce4a4a15a078027d971ee3554569a6452ded6cf3ad7ab` (`aa675489`, unchanged, `trailing_nl=True`)
  - Primary source `tools/.arxiv_cache/eprint/math_0509316.src`: `32d5236cea060dc808bc97818195d2b143edbf16003994a51a596767ebbdce73` (`32d5236c`)

## R2 Delta Check

1. **`B1` (`PROOF.md:L136`) — CLOSED:** Confirmed `PROOF.md:L136` now reads `\bigl(\frac{N}{2}-1\bigr)\frac{2(s/2-1)(s/4-1)}{3}`, matching decomposition (3) and `L138–140` verbatim and evaluating identically to `0` across exact rational checks for $m = 2, \dots, 10$ (diff is strictly the single-token fix `+20` bytes from `14,114` to `14,134`).
2. **`N1` (Trailing Newlines) — CLOSED (R1 false alarm retracted):** Byte-level EOF check confirms single trailing `\n` (`last2`: `b'.\n'`, `b'.\n'`, `b')\n'`, `trailing_nl=True`) on all three files `TARGET.md`, `PROOF.md`, and `verify.py` (R1's `trailing_nl=False` resulted from an escaped `b'\\n'` literal inside the R1 diagnostic command).
3. **Verification Command:** Re-executed `.venv/bin/python -B -W error -u targets/heninger-math0509316-preparata-roots/verify.py` — exit `0`, `PASS` (AST `2,455` nodes, `imports=[]`, `0` float/complex/div/fdiv/pow, `26` asserts).
4. **Audit Label:** `"written proof, internally audited"`.
