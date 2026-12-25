# Adversarial Audit Report: `bes-1310.8182-cod-cardinality-mult`

- **Auditor:** `audit-1` (strictly blind Pro audit; read only `CHARTER.md`, `TARGET.md`, `PROOF.md`, `verify.py`, and primary source `arXiv:1310.8182v2`)
- **Date (UTC):** 2026-12-25 (updated post-fix re-audit)
- **Verdict:** **`PASS`**

## Executive Summary

The **mathematical proof is sound, complete, and independently verified** — the six-step construction settles Alexis Bès's 2013 open problem affirmatively for every arity $n \ge 1$ and every cardinality relation $R \subseteq \mathcal{F}^n$ whose $\operatorname{cod}(R)$ is not FO-definable in $(\mathbb{N}, +, V_2)$, with no quantifier drift, no hidden hypotheses, and no gaps in Lemma 1, Lemma 2 (Hamming Connectivity Lemma), or the FO definability chain ($\widehat{U} \to \mathrm{Pow}_2 \to \mathrm{EqNonZeroBits} \to \mathrm{Bit}/V_2 \to \mathrm{ExpPow2} \to \mathrm{Exp} \to {\mid} \to \mathrm{Lcm} \to \mathrm{Sq} \to \mathrm{Mul}$).

### Re-Audit Verification of Fixes (`NEEDS_FIX` $\to$ `PASS`)
All four required fixes (plus the optional line-180 polish) from the initial audit were verified directly via `git diff` and live re-execution of `verify.py`:
1. **`PROOF.md` line 19:** Replaced draft parenthetical for $1$ with exact `$u \neq 0 \land \forall v\,(v = 0 \lor \exists w\,(v = u + w))$` (false formula and `?` removed).
2. **`PROOF.md` line 32:** Changed `Partition $\mathbb{N}^n$` to `Cover $\mathbb{N}^n$`.
3. **`PROOF.md` line 69:** Fixed (F3) bound justification to use `$q \le b - 1$`, `$q - j \ge 1$`, `$a \le z_j \le \min(j, z - 1)$`, and `$z \le b - 1$`, establishing `$2 \le (b + 1 - q) + (j - a) \le b$` and `$2 \le z + 1 - a \le b$`.
4. **`verify.py` lines 613–619:** Added exhaustive `for u_bad in range(2 * v_bad): assert not fo_exppow2_check_witness(p, v_bad, u_bad)` loop and updated comment bound to `2 * v_bad`.
5. **`PROOF.md` line 180:** Polished to `standard first-order arithmetic $(\mathbb{N}, +, \times)$`.

Re-run of `.venv/bin/python -B -W error -u targets/bes-1310.8182-cod-cardinality-mult/verify.py`: `EXIT=0`, `AST_CLEAN lines=671`, `ALL_CHECKS_PASSED`. Zero remaining blocking defects; ready for Gate 3 novelty verification.

---

## 1. Primary-Source Exact Statement, Definitions, Quantifiers, and Hypotheses

Verified directly against the LaTeX source `MSOcard-rev-final301013.tex` fetched from `https://arxiv.org/e-print/1310.8182v2` (published as *LMCS* **9**(4:18):1–17, 2013, `doi:10.2168/LMCS-9(4:18)2013`).

- **Exact quote check:** `TARGET.md` matches `\section{Open problems}`, paragraph 1 (`MSOcard-rev-final301013.tex`, lines 829–831) verbatim (up to harmless LaTeX macro expansion `\N` $\to$ `\mathbb{N}` and `$cod(R)$` $\to$ `\mathrm{cod}(R)`).
- **Domain and conventions:** Bès uses $\mathbb{N} = \{0, 1, 2, \dots\}$, $\mathcal{F}$ = finite subsets of $\mathbb{N}$, $\operatorname{cod}(X) = \sum_{i \in X} 2^i$ (a bijection $\mathcal{F} \to \mathbb{N}$ with $|\emptyset| = 0 = s_2(0)$ and $|X| = s_2(\operatorname{cod}(X))$), extended coordinatewise to $\mathcal{F}^n \to \mathbb{N}^n$, and $V_2(x)$ = greatest power of $2$ dividing $x$ with $V_2(0) = 0$ (Remark~\ref{rem:FO}, lines 543–559). `PROOF.md` matches every convention exactly.
- **Cardinality relation definition:** Bès Section 2 (lines 254–264) defines cardinality relations $R \subseteq \mathcal{F}^n$ for every $n \ge 1$ with $\mathcal{I}(R) = \{(|X_1|, \dots, |X_n|) : (X_1, \dots, X_n) \in R\} \subseteq \mathbb{N}^n$. Matches `PROOF.md` exactly.
- **Hypothesis equivalence:** Bès Remark~\ref{rem:FO} explicitly states that $R \subseteq \mathcal{F}^n$ is WMSO-definable in $(\mathbb{N}, <)$ iff $\operatorname{cod}(R)$ is FO-definable in $(\mathbb{N}, +, V_2)$ (via Büchi–Elgot–Trakhtenbrot + Büchi–Bruyère, including the empty-tuple/zero boundary case where $c(\emptyset, \dots, \emptyset) = \varepsilon$).
- **External theorem used:** Only Bès Theorem~\ref{thm:caract} $(1) \Leftrightarrow (2)$ (lines 310–324): $R \subseteq \mathcal{F}^n$ is WMSO-definable in $(\mathbb{N}, <)$ iff $\mathcal{I}(R)$ is a finite union of Cartesian products $E_1 \times \dots \times E_n$ of ultimately periodic subsets of $\mathbb{N}$ (recognizable). Verified self-contained and exact in Bès's paper.
- **Quantifiers & uniformity:** Theorem in `PROOF.md` quantifies over all $n \ge 1$ and all cardinality relations $R \subseteq \mathcal{F}^n$ (no hidden computability assumption; all hardcoded constants $w_j$ and $c \in E_{\mathrm{fp}}$ are fixed natural numbers depending only on $R$, hence parameter-free FO-definable in $(\mathbb{N}, +)$). **No quantifier drift.**

---

## 2. Step-by-Step Adversarial Proof Audit

### Preliminaries (`PROOF.md` lines 13–20)
- **Defect 1 (must fix, line 18):**
  > `In $(\mathbb{N}, +)$, the constants $0$ ($z + z = z$), $1$ (the unique $u$ with $u \neq 0$ and $\forall v\, (v + v \neq u)$? More cleanly: $\forall v\, (v = 0 \lor \exists w\, (v = u + w))$), ...`
  - First, `$\forall v\,(v + v \neq u)$` holds for *every odd integer* $u \in \{1, 3, 5, \dots\}$, not uniquely $u = 1$, and leaving a scratchpad question mark (`? More cleanly:`) in `PROOF.md` is an unedited draft error.
  - Second, `$\forall v\,(v = 0 \lor \exists w\,(v = u + w))$` is satisfied by $u = 0$ (take $w = v$) unless `$u \neq 0$` is explicitly conjoined.
  - **Required fix:** Replace the parenthetical with `(the unique $u$ with $u \neq 0 \land \forall v\,(v = 0 \lor \exists w\,(v = u + w))$)` (removing the false draft formula and `?`).
- All other preliminaries ($s_2$ surjectivity, $s_2(2y + 1) = s_2(y) + 1$, definability of $<$, truncated subtraction, constant multiples) are exact.

### Step 1: Non-Ultimately-Periodic Coordinate and Non-Constant Slice (`PROOF.md` lines 24–45)
- **Lemma 1:** Proof by induction on $n \ge 1$ is mathematically sound (verified for $n = 1$, $a = 0$, empty $S \cap [a, \infty)^n$, and mixed-coordinate relations). Notice that the stronger coordinatewise definition (requiring only $m_i \ge a_i$, with other coordinates ranging over all of $\mathbb{N}$) cleanly handles STRUP-but-non-recognizable relations such as Bès's $R_4(X, Y) \iff (|X| \text{ prime} \land |Y| \le 3)$, avoiding section induction.
  - **Defect 3 (must fix, line 31):** Writes "Partition $\mathbb{N}^n$ into the box $[a, \infty)^n$ and the finitely many hyperplanes $H_{i,c}$...". For $n \ge 2$ and $a \ge 1$, the hyperplanes $H_{i,c}$ and $H_{j,d}$ ($i \neq j$) are not disjoint, so this is a finite **cover**, not a partition. Taking the union of $S \cap [a, \infty)^n$ and $S \cap H_{i,c}$ still equals $S$; change "Partition" to "Cover".
- **Non-constant slice $U$:** Failing ultimate periodicity in coordinate $i_0$ with $(a_{i_0}, p_{i_0}) = (1, 1)$ gives a witness tuple with $k_0 \ge 1$ where membership flips between $k_0$ and $k_0 + 1$, guaranteeing that $U$ is non-constant on $\{1, 2, 3, \dots\}$ (avoiding $0$) and that $M \ge 2$ exists with $U \cap \{1, \dots, M\} \notin \{\emptyset, \{1, \dots, M\}\}$. Hardcoding $w_j = 2^{c_j} - 1$ works for all $c_j \ge 0$ (including $c_j = 0 \implies w_j = 0$, $s_2(0) = 0$). **Sound.**

### Step 2: Lemma 2 — Hamming Connectivity Lemma (`PROOF.md` lines 49–85)
- **Carry families (F1), (F2), (F3):**
  - **(F1):** Exact; $u \leftrightarrow u + p$ iff $u, u + p \in \{1, \dots, b + 1\}$.
  - **(F2):** Exact binary identity $(2^{b+1} - 1) + 2^j - \sum_{i \in U} 2^i = 2^{b+1} + \sum_{i \in \{0, \dots, j-1\} \setminus U} 2^i$ (checked including $j = 0$); endpoints $j + 1 - a \in \{1, \dots, b\}$ and $z + 2 - a \in \{2, \dots, b + 1\}$.
  - **(F3):** Exact binary identity $(2^{b+1} - 1) - 2^q + 2^j - \sum_{i \in U} 2^i = \sum_{i = q}^{b} 2^i + \sum_{i \in \{0, \dots, j-1\} \setminus U} 2^i$ with disjoint ranges since $j < q < b$. Both endpoints genuinely lie in $\{2, \dots, b\}$.
  - **Defect 2 (must fix, line 62):** The justification states: *"Since $z_j \le z - 1$ (as $q \in Z$ satisfies $q > j$), $z_j \le j$, and $1 \le q - j \le b - 1$, both values lie in $\{2, \dots, b\}$."* The bound $q - j \le b - 1$ alone yields $b + 1 - (q - j) - a \ge 2 - a$, which fails for $a \ge 1$. The actual lower bound is $(b + 1 - q) + (j - a) \ge 2 + 0 = 2$, using $q \le b - 1$ (from $q < b$) and $a \le z_j \le j$ (while $q - j \ge 1$ and $a \ge 0$ give the upper bound $\le b$, and $z \le b - 1$ gives $z + 1 - a \le b$). Fix that one-line justification.
- **Exhaustive case split (Cases 1, 2, 3a–3d):**
  - Checked all inequalities and boundary cases, including $b = 2, r = 1$ (where Substep 3.1 uses a trivial self-loop $2 \leftrightarrow 2$, already covered by the definition of $\leftrightarrow$), Case 2 ceiling step $u + (l - 1)p \le z$, Case 3 maximality of $j_0, t \implies z = z_0 + t$, and all three subcases of Substep 3.4 ($b - 1 \in O$; $b - 1 \in Z, z_0 \ge 1$; $b - 1 \in Z, z_0 = 0$) plus the final $i_k + 1 - z_{i_k} = k$ identity. **Completely sound.**

### Step 3: FO Definition of $\mathrm{Pow}_2$ (`PROOF.md` lines 89–101)
- $\Psi(x)$ is strictly FO in $(\mathbb{N}, +, \operatorname{cod}(R))$, holds for all $2^i$ ($i \ge 0$, including $i = 0$ where $x = 1, y = 0$), and fails for every non-power-of-$2$ $x \ge 2^M$ by Lemma 2 since $\{1, \dots, M\} \subseteq \{1, \dots, b\}$.
- Excluding the fixed finite set $E_{\mathrm{fp}} \subseteq \{1, \dots, 2^M - 1\}$ (possibly empty, in which case the empty conjunction is $\top$) gives an exact parameter-free FO definition of $\mathrm{Pow}_2$. **Completely sound.**

### Step 4: FO Definition of $\mathrm{EqNonZeroBits}$ (`PROOF.md` lines 105–121)
- Fixed arity $n$ gives a fixed finite block of $n - 1$ universal quantifiers (none when $n = 1$).
- For $p = 2^L, q = 2^{L+k} \in \mathrm{Pow}_2$ with $q \ge p > \max(x, y)$, $q - p \in \mathbb{N}$ has $k$ ones all at bit positions $\ge L$, strictly above all $1$-bits of $x$ and $y$, so $s_2(x + q - p) = s_2(x) + k$ and $s_2(y + q - p) = s_2(y) + k$ (checked including $k = 0$ and $x = 0$ or $y = 0$).
- Surjectivity of $s_2 : \mathbb{N} \to \mathbb{N}$ and non-ultimate-periodicity in coordinate $i_0$ rule out any pair with $s_2(x) < s_2(y)$. **Completely sound.**

### Step 5: FO Definitions of $\mathrm{Bit}$, $V_2$, $\mathrm{ExpPow2}$, $\mathrm{Exp}$ (`PROOF.md` lines 125–151)
- **$\mathrm{Bit}(p, x)$ & $V_2(x)$:** Checked $x = 0$, $p > x$, bit $i = 1$, and borrow cascade when bit $i = 0$ ($s_2(x - 2^i) = s_2(x) + (j - i) - 1 \ge s_2(x)$). Exact.
- **$\mathrm{Consec}(u, v, z)$ & $\mathrm{prefix}(a, p)$:** Exact FO definitions; unique $r \le a$ exists for all $a, p \in \mathbb{N}$.
- **$\mathrm{ExpPow2}(p, v)$:** Checked edge cases $v = 1$ (rejected by $\neg\mathrm{Bit}(1, u) \land \mathrm{Bit}(v, u)$) and $p = 1$ ($v = 2$, witnessed by $u = 2$, vacuous $\mathrm{Consec}$, $s_2(2) = s_2(1) = 1$, any $v \ge 4$ forces $s_2(u) \ge 2$). No subtraction underflow ($q_1 \ge 2$, $2p \ge 2$). Exact.
- **$\mathrm{Exp}(a, w)$:** Checked $a = 0$, $s_2(a) = 1$, and $s_2(a) \ge 2$. Crucially, the proof explicitly requires $t', t$ to be **$1$-bits of $y$**, guaranteeing unique prefix-weight matching $t_k \leftrightarrow p_k$, $t_k > t_{k-1}$ (no subtraction underflow), $v = 2^{p_k} \ge 4$, and non-vacuous witnesses for the universal implication. (Optional clarity polish: writing out the explicit FO formula for the third bullet with $\mathrm{Bit}(t', y) \land \mathrm{Bit}(t, y)$ visible makes this even clearer, though the prose specification is already unambiguous.) **Completely sound.**

### Step 6: Divisibility, LCM, Squaring, Multiplication (`PROOF.md` lines 155–180)
- **$a \mid b$:** Exact for all $a, b \ge 1$ (and in fact holds on all of $\mathbb{N}^2$ including $0$). Only called with positive arguments in $\mathrm{Lcm}$.
- **$\mathrm{Lcm}$, $\mathrm{Sq}$, $\mathrm{Mul}$:** All exact, including $x = 0$, $a = 0$, $b = 0$.
- **Minor phrasing nit (line 180):** "interprets Peano arithmetic $(\mathbb{N}, +, \times)$" — more precisely, $(\mathbb{N}, +, \times)$ is standard arithmetic (whose theory $\mathrm{Th}(\mathbb{N}, +, \times)$ is true first-order arithmetic, undecidable by Gödel/Tarski).

---

## 3. Verification Execution & Independent Zero-Shared-Code Audit

### Target `verify.py` Execution
Command:
```bash
.venv/bin/python -B -W error -u targets/bes-1310.8182-cod-cardinality-mult/verify.py
```
Raw output (`EXIT=0`):
```text
AST_CLEAN lines=670
ALL_CHECKS_PASSED
```

### Defect Found in `verify.py`
- **Defect 4 (must fix, `verify.py` lines 582–586):**
  ```python
        # Wrong v must fail (test small r <= 2 exhaustively over u < 2^(v_bad+1))
        if r <= 2:
            for v_bad in [1, 2, 4, 8, 16]:
                if v_bad == v:
                    continue
                assert not fo_exppow2_check_witness(p, v_bad, u)
  ```
  The comment claims an exhaustive check over `u`, whereas the code only evaluates `fo_exppow2_check_witness(p, v_bad, u)` at the single `u` built for the true `(p, v)`. Because `u < 2 * v_bad` is enforced by `u < (v_bad << 1)`, an actual exhaustive loop `for u_bad in range(2 * v_bad): assert not fo_exppow2_check_witness(p, v_bad, u_bad)` is trivial and fast (and also fix the misleading `2^(v_bad+1)` in the comment to `2 * v_bad`).
- *(Non-blocking observation)* `verify.py`'s `test_step4_eq_non_zero_bits` checks the semantic shift `s2(x) + k` rather than literal `x + q - p` over powers of $2$, and `fo_sq` uses `L % x == 0` instead of `fo_div_check`. Both literal FO formulas were tested in the independent check below.

### Independent Zero-Shared-Code Check (`/tmp/audit_bes/independent_check.py`)
Wrote a completely independent Python script testing:
1. All 12,241 valid tuples of (F1) (2,258), (F2) (4,607), and (F3) (5,376) across $b \in [2, 8]$ for exact algebraic binary identities and claimed endpoint bounds.
2. Full graph $G_x$ connectivity (from all $0 \le y < x$) for $b \in [2, 9]$, plus full proof-case replay with concrete witnesses $y$ for $b \in [2, 10]$ and adversarial cases up to $b = 50$ hitting every single branch (`C1`, `C2`, `C3_nogap`, `C3_gap_b1O`, `C3_gap_z0pos`, `C3_gap_z0zero`).
3. End-to-end Steps 1, 3, and 4 using literal powers of $2$ ($x + q - p$) on adversarial non-recognizable relations including Bès's STRUP non-recognizable $R_4(X, Y) \iff (|X| \text{ prime} \land |Y| \le 3)$ and zero-slice-only $R_5(X, Y) \iff (|X| = 0 \land |Y| \text{ square})$.
4. Literal FO semantics with **exhaustive witness search** over all $u < 2v$ (plus overflow check) for $\mathrm{ExpPow2}(p, v)$ ($p \in \{1, 2, 4, 8\}$, $v \in \{1, \dots, 512\}$), over all $y < 2w$ for $\mathrm{Exp}(a, w)$ ($a \in \{0, \dots, 8\}$, $w \in \{1, \dots, 512\}$), over all $z < 2^{b+1}$ for $a \mid b$ ($a, b \in \{0, \dots, 10\}$, including $0$), and chained literal $\mathrm{Div} \to \mathrm{Lcm} \to \mathrm{Sq} \to \mathrm{Mul}$.

Command:
```bash
.venv/bin/python -B -W error -u /tmp/audit_bes/independent_check.py
```
Raw output (`EXIT=0`):
```text
[OK] Families F1/F2/F3 exact identities & bounds: F1=2258, F2=4607, F3=5376
[OK] Lemma 2 full G_x (b<=9) & proof cases (b<=10 + adv up to b=50): {'C1': 14, 'C2': 55, 'C3_nogap': 1343, 'C3_gap_b1O': 442, 'C3_gap_z0pos': 200, 'C3_gap_z0zero': 31}
[OK] End-to-end Steps 1/3/4 on R4_Bes_STRUP: M=2, |E_fp|=0
[OK] End-to-end Steps 1/3/4 on R5_zero_slice_only: M=2, |E_fp|=0
[OK] End-to-end Steps 1/3/4 on R6_shifted_eq: M=5, |E_fp|=11
[OK] End-to-end Steps 1/3/4 on R7_unary_primes: M=2, |E_fp|=0
[OK] End-to-end Steps 1/3/4 on R8_ternary_sum: M=3, |E_fp|=1
[OK] EXHAUSTIVE ExpPow2(p, v) verified over ALL u in N (u < 2v + overflow check) for p in {1,2,4,8}, v in {1..512}
[OK] EXHAUSTIVE Exp(a, w) verified over ALL y in N (y < 2w) for a in 0..8, w in {1..512}
[OK] EXHAUSTIVE Div(a, b) verified over ALL z < 2^(b+1) for ALL a, b in 0..10 (incl. 0)
[OK] Literal chained Div -> Lcm -> Sq -> Mul verified exhaustively
INDEPENDENT_AUDIT_ALL_PASS
```

---

## 4. Prior-Art Citation Check (OpenAlex / Residuals)

Checked OpenAlex (`W2052875987`, `doi:10.2168/LMCS-9(4:18)2013`, HTTP 200; stopped immediately on HTTP 429 during follow-up title search): **8 citing works** returned, including two items worth recording explicitly for Gate 3:
1. **Mikhail R. Starchak (2023)**, *On the Existential Arithmetics with Addition and Bitwise Minimum*, FoSSaCS 2023 (`doi:10.1007/978-3-031-30829-1_9`, `W4366503913`): OpenAlex abstract verified. Studies existential FO definability in $(\mathbb{N}, +, \min_k, \mathrm{EqNZB}_k, \smallfrown_k)$ (which includes bitwise minimum $\min_k$, strictly stronger than $+$ alone, and only the specific predicate $\mathrm{EqNZB}_k$). Does **not** address arbitrary cardinality relations in $(\mathbb{N}, +, \operatorname{cod}(R))$.
2. **Alex Malachevsky (Aug. 31, 2026)**, *Reflections on the Prime-Status Corridor with Commander Sol: From Exact Primehood without Order to Cardinality-Induced Arithmetic* (`doi:10.5281/zenodo.22208696`, `W7204838978`, not in Gate 2's 4/5 citers): full 15-page English PDF (`Prime_Status_Corridor_EN_v1.0.pdf`) inspected directly via Zenodo API. Section 14 only transfers Bès's WMSO Theorem~\ref{thm:indeci} to squarefree carriers with order; it does **not** mention $\operatorname{cod}(R)$, $V_2$, $\mathrm{EqNonZeroBits}$, or Bès's Section 5 open problem.
3. Remaining 6 OpenAlex citers (Hieronymi–Schulz 2022/2024 Cobham's theorem, Courcelle–Durand 2013/2015 fly-automata, Bès–Choffrut 2021/2022 real addition) and OpenAlex search for `EqNonZeroBits` (1 hit: Starchak 2023) show no prior resolution.

---

## 5. Resolution Status of Initial Audit Findings

All items from the initial `NEEDS_FIX` pass are **RESOLVED** (verified via `git diff` and live re-run of `verify.py` -> `AST_CLEAN lines=671`, `ALL_CHECKS_PASSED`, `EXIT=0`):
1. **`PROOF.md` line 19:** Resolved (`$u \neq 0 \land \forall v\,(v = 0 \lor \exists w\,(v = u + w))$`).
2. **`PROOF.md` line 32:** Resolved (`Cover $\mathbb{N}^n$`).
3. **`PROOF.md` line 69:** Resolved (`$q \le b - 1$`, `$q - j \ge 1$`, `$a \le z_j \le \min(j, z - 1)$`, `$z \le b - 1$`).
4. **`verify.py` lines 613–619:** Resolved (exhaustive `for u_bad in range(2 * v_bad)` loop + comment `2 * v_bad`).
5. **`PROOF.md` line 180:** Resolved (`standard first-order arithmetic $(\mathbb{N}, +, \times)$`).

**Final Verdict: `PASS`** — ready for Gate 3 novelty verification (`@watch-1`).
