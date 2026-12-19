# Blind Audit Report: `bw-1412.4247-majority-val21`

- **Auditor:** `audit-b-1` (strictly blind Pro audit)
- **Target files audited:** `TARGET.md`, `PROOF.md` (primary source `arXiv:1412.4247v1` extracted independently; no author notes or attempt logs read)
- **Verdict: PASS**

---

## 1. Primary-Source Verification

Verified verbatim against `arXiv:1412.4247v1` (`MinorityGame19.tex`, Mark Wildon, December 2014):

1. **Majority Game Model (`MinorityGame19.tex` §4 L423–451, §8.2 L1441–1450):**
   - When spies always lie and excess of knights over spies is at least $e$, a game position is a finite multiset $M$ of component weights $|Y_i| - |Z_i| \ge 0$ with total weight $\|M\| = 2s + e$ ($s = (\|M\| - e)/2$ is the remaining spy budget).
   - A component of weight $c$ has unambiguous identities iff $c \ge s + 1$; pairing $a \le b$ yields $\{a+b\}$ (budget $s$) on `SAME` or $\{b-a\}$ (budget $s-a$) on `DIFF`. Keeping $0$-weight components aligns $|M| - W(M, s)$ identically with $V_e(M)$ (the number of components remaining at termination).
2. **Exact Conjecture & Corollary (`MinorityGame19.tex` §8.2, L1467–1510):**
   - **Conjecture 8.3 (`\label{conj:val21}`, L1467–1469):** *"Let $k, a \in \mathbf{N}$ be such that $a < k$. Then $V_1(\{2^a, 1^{2k - 2a - 1}\}) = B(k - 1) + 1$."*
   - **Corollary 8.4 (`\label{cor:cor}`, L1481–1487):** Explicitly stated as *"(Conditional on Conjecture 8.3)"*, and its proof (L1490–1510) depends solely on Conjecture 8.3.
3. **Exact Settlement:**
   - `PROOF.md` unconditionally proves Conjecture 8.3 for all integers $k \ge 1$ and $0 \le a < k$ (covering both conventions $0 \in \mathbf{N}$ and $0 \notin \mathbf{N}$) and thereby renders Corollary 8.4 unconditional.

---

## 2. Line-by-Line Mathematical Audit

| Section / Lines | Claim | Audit Status & Verification |
|---|---|---|
| §1–§2 (`L1–35`) | Statement, game-tree recurrence $W(M, s)$, $V_e(M) = |M| - W(M, (\|M\|-e)/2)$ | **PASS.** Recurrence matches Wildon / Britnell–Wildon exactly; non-terminal $\max(M) \le s$ with $\|M\| \ge 2s+1$ forces $|M| \ge 2$ and $s - a \ge 0$. |
| Lemma 0 (`L36–44`) | $W(M \sqcup \{0\}, s) = W(M, s)$ | **PASS.** Clean induction on $|M| \ge 1$; pairing the distinguished $0$ with any $c \in M$ (including another $0$) returns $(M, s)$ on both replies at cost $1 + W(M, s) > W(M, s)$. |
| Lemma 1 (`L52–82`) | $W(M, s) \ge |M| - v_2(D_e(M, s)) - e$ for $e \in \{1, 2\}$ | **PASS.** Transition identity from $(1+x^a)(1+x^b) = (1+x^{a+b}) + x^a(1+x^{b-a})$ is exact. Terminal divisibility verified for both $e=1$ ($d \le s \Rightarrow D_1 = (-1)^s P(-1)$, divisible by $2^{|M|-1}$) and $e=2$ ($d \le s+1 \Rightarrow D_2 = (-1)^s((s+1)P(-1)+P'(-1))$, divisible by $2^{|M|-2}$ for $|M| \ge 3$ and trivial for $|M| \le 2$, including $0$-weight elements where $\frac{d}{dx}(1+x^0) = 0$). Induction on $|M|$ via the ultrametric inequality for $v_2$ is airtight. |
| Lemma 2 (`L88–110`) | $S(r, a) = \sum_{j=0}^a (-2)^j \binom{a}{j}\binom{2(r-j)}{r-j}$; $v_2(S(r,a)) = B(r)$ if $r$ even or $a$ even | **PASS.** Binomial expansion of $1 + x^2 = (1+x)^2 - 2x$ is exact. Legendre's formula $v_2(m!) = m - B(m)$ gives $v_2(T_0) = B(r)$, $v_2(T_j) \ge B(r) + (j - B(j)) \ge B(r) + 1$ for $j \ge 2$, and $v_2(T_1) = B(r) + v_2(a) + v_2(r) \ge B(r) + 1$ whenever $r$ is even or $a \ge 2$ is even (and $T_1$ is absent for $a = 0$). Ultrametric property gives $v_2(S(r, a)) = B(r)$. |
| Lemma 3 (`L118–158`) | Two-sided unit monotonicity $\mathbf{(I_+)}$ & $\mathbf{(I_-)}$ for $\|R\| + c \ge 2s + 2$ | **PASS.** Closed mutual induction on $|R| \ge 0$. Base $|R| = 0$ is terminal ($c \ge 2s+2 > s$). Every subcase of both $\mathbf{(I_+)}$ (Subcase 1 `SAME`/`DIFF`, Subcase 2 `SAME`, `DIFF` $x \le c \to I_+$, `DIFF` $x \ge c+1 \to I_-$ with $c' = x-c \ge 1$) and $\mathbf{(I_-)}$ (Subcase 1 `SAME`/`DIFF`, Subcase 2 `SAME`, `DIFF` $x \le c-1 \to I_-$, `DIFF` $x \ge c \to I_+$ with $c' = x-c \ge 0$) was checked line-by-line: all budget non-negativity, $|R|$ drop, and $\|R'\| + c' \ge 2s' + 2$ invariants hold exactly. |
| Lemma 4 (`L166–202`) | 2-halving upper bound & $W(\{2^a, 1^{2r-2a+1}\}, r) \le 2r - a - B(r)$ | **PASS.** Part (1): when RHS is terminal, LHS is terminal ($0 \le 0$); when RHS is non-terminal ($\max(R) \le s, t \le s$), LHS is automatically non-terminal as well ($\max(2R, 2t+\sigma) \le 2s + \frac{\sigma+1}{2}$), and all 6 branches (`SAME`/`DIFF` across Case 1 and Case 2 with $\sigma = \pm 1$) satisfy the IH cleanly. Part (2): $r = 0$ base, $a = r$ split into $r = 2m$ ($\sigma = -1$) and $r = 2m+1$ ($\sigma = +1$ + Lemma 0), and downward induction $a < r$ via query $\{1, 1\}$ (`SAME` $\to a+1$, `DIFF` $\to r-1$ with $B(r-1) = B(r) - 1 + v_2(r) \ge B(r) - 1$) are completely exact. |
| §7 Main Theorem & Corollary (`L208–242`) | Exact $V_1(\{2^a, 1^{2k-2a-1}\}) = B(k-1) + 1$ & unconditional Corollary 8.4 | **PASS.** Case 1 ($r$ even or $a$ even) follows directly from Lemma 1 ($e=1$) and Lemma 2 ($D_1 = S(r, a)$). Case 2 ($r$ odd and $a$ odd): setting $r_0 = r-1$ (even), $a_0 = a-1$ (even), $M_1 = \{2^{a_0}, 1^{2r_0-2a_0+2}\}$, Lemma 3 $\mathbf{(I_+)}$ gives $W(M, r) \ge W(M_1, r_0)$, Lemma 1 ($e=2$) gives $W(M_1, r_0) \ge |M_1| - v_2(D_2(M_1, r_0)) - 2$, and $D_2(M_1, r_0) = S(r_0, a_0)$ has $v_2 = B(r_0) = B(r) - 1$, yielding $W(M, r) \ge 2r - a - B(r)$. Matches Lemma 4(2) identically. |

---

## 3. Independent Exact Zero-Float Verification (Pre-`verify.py`)

Before inspecting `verify.py`, we wrote and executed `scratch/independent_check_bw1412.py` under `.venv/bin/python -B -W error -u` (AST-verified strictly zero float constants and zero `ast.Div` nodes, pure `int`, raw `0`-keeping game-tree solver `W_exact`):

- **Exit code:** `0` (`ALL INDEPENDENT ZERO-FLOAT CHECKS PASSED.`).
- **Lemma 0:** Verified $1{,}764$ $(M, s)$ states (including existing $0$-weights).
- **Lemma 1 ($e=1,2$):** Verified $403$ positions (direct truncated power series $D_e$, transitions, exact terminal formulas including $P'(-1)$, and lower bounds).
- **Lemma 2:** Verified exact polynomial vs. binomial sum ($r \le 25$) and $v_2(S(r,a)) = B(r)$ across $3{,}876$ even-$r$/even-$a$ pairs ($r \le 100$); also confirmed $91$ odd-odd pairs ($r \le 25$) strictly exceed $B(r)$, confirming the necessity of the Case-2 bridge.
- **Lemma 3:** Verified $1{,}915$ $\mathbf{(I_+)}$ and $1{,}440$ $\mathbf{(I_-)}$ instances via exact `W_exact`.
- **Lemma 4(1):** Verified $901$ 2-halving instances ($\sigma = \pm 1$).
- **Conjecture 8.3:** Exact raw `0`-keeping game-tree DP matched $V_1 = B(k-1)+1$ and $W = 2r - a - B(r)$ across all $66$ pairs ($1 \le k \le 11$, $0 \le a < k$), including all $15$ odd-odd bridge chains $W(M, r) \ge W(M_1, r_0) \ge |M_1| - v_2(D_2) - 2$.

---

## 4. Mechanical `verify.py` Run

After completing the blind audit and independent check, we inspected and ran:
```
.venv/bin/python -B -W error -u targets/bw-1412.4247-majority-val21/verify.py
```
- **Result:** Exit code `0`, `PASS` (pure `int`, zero floats; verifies all 5 lemmas + exact DP for all $78$ pairs $1 \le k \le 12$, including $21$ odd-odd proof chains).

---

## 5. Verdict

**Verdict: PASS.** The proof of Mark Wildon's Conjecture 8.3 (and unconditional Corollary 8.4) is complete, self-contained, elementary, and completely airtight (zero gaps and zero typos found).
