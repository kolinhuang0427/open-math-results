# Blind Adversarial Pro Audit (`audit-2`) — `dukes-0412222-maj-logconcave`

- **Verdict:** **`PASS`** (0 blocking defects, 0 minor defects)
- **Auditor:** `audit-2` (`auto` / blind Pro; read ONLY `TARGET.md`, `PROOF.md`, `verify.py`, `notes/check-1-report.md`, `notes/novelty-gate2-watch-4.md`, `notes/novelty-gate3-watch-1.md`, and extracted primary `.tex` source `math_0412222.src`; zero scout/triage commentary read)
- **Target:** W. M. B. Dukes, *"Permutation statistics on involutions"*, `arXiv:math/0412222v1` (2004-12-11, **22.0 yrs**) / *European J. Combin.* **28**(1):186–198 (Jan 2007), `doi:10.1016/j.ejc.2005.07.014`, Section 4 **`Conjecture 4.1(i)`** (`\label{myconjecture}`, L821–825)
- **Claimed Resolution:** **DISPROVED (`FALSE`)** unconditionally for **every** $n \ge 4$ via $(a_{n,0}, a_{n,1}, a_{n,2}) = (1, 1, 2) \implies a_{n,1}^2 = 1 < 2 = a_{n,0} a_{n,2}$ (and symmetric twin $i = \binom{n}{2} - 1$), plus interior non-boundary failures ($2 \le i \le \binom{n}{2} - 2$) at $n = 6, 8, 9$.

---

## 1. Exact Primary-Statement & Numbering Verification (`CHARTER.md` L15)

Independently extracted `tools/.arxiv_cache/eprint/math_0412222.src` (`paper.tex`, 921 lines, 49,926 bytes) and parsed all active `\section`s, `\newtheorem` environments, and Dukes's printed $\mathcal{I}_{10}^{\mathrm{maj}}(x)$:

- **Shared `[proposition]` counter (`paper.tex` L8–11):** `\newtheorem{proposition}{Proposition}[section]` shared by `corollary`, `theorem`, `conjecture`. Active sections: `1` (L285), `2` (L317), `3` (L612), `4` (`Comments`, L812).
- **Exact numbering verified:**
  - Section 2 (`L317`): `Theorem 2.1` (L319), `Corollary 2.2` (L343), `Theorem 2.3` (L354), **`Corollary 2.4`** (L395–397: *"The polynomials $\DP{n}{t}$ and $\MP{n}{t}$ are symmetric"* — cited accurately in `PROOF.md` L39).
  - Section 4 (`L812`): **`Conjecture 4.1`** (`\label{myconjecture}`, L821–834; first and sole numbered environment in Section 4).
- **Definitions (`paper.tex` L289–306):** $I_n := \{\sigma \in S_n : \sigma^2 = \mathrm{id}\}$ (explicitly includes $\mathrm{id}$), $\mathrm{Des}(\sigma) := \{i : 1 \le i < n,\ \sigma_i > \sigma_{i+1}\}$, $\mathrm{maj}(\sigma) := \sum_{i \in \mathrm{Des}(\sigma)} i$, $\mathcal{I}_n^{\mathrm{maj}}(x) := \sum_{\sigma \in I_n} x^{\mathrm{maj}(\sigma)}$ (`\MP{n}{x}` L30, `\POLY` L41/L303).
- **Verbatim Conjecture 4.1(i) (`paper.tex` L821–825):**
  > *For all $n \ge 4$, (i) the sequence $\{[q^i]\mathcal{I}_n^{\mathrm{maj}}(q)\}_{i=0}^{\binom{n}{2}}$ is log-concave.*
  Note that part (ii) immediately below (L826) explicitly restricts to $2 \le i \le \binom{n}{2} - 2$, whereas part (i) explicitly asserts log-concavity for the full sequence $0 \le i \le \binom{n}{2}$; moreover, `PROOF.md` Theorem 2 refutes even the interior restriction $2 \le i \le \binom{n}{2} - 2$.
- **Direct check of Dukes's printed $\mathcal{I}_{10}^{\mathrm{maj}}(x)$ (`paper.tex` L840–845):** Parsed all 46 coefficients directly from `.tex`; starts `1 + x + 2x^2 + 4x^3 + 7x^4 + ...` and ends `... + 2x^{43} + x^{44} + x^{45}` (sum `9496`), matching `PROOF.md` L41 and L57 verbatim.

---

## 2. Line-by-Line Mathematical Audit of `PROOF.md`

- **Theorem 1 (L11–41, Universal Failure for Every $n \ge 4$):**
  - **$a_{n,0} = 1$ (L23):** $\mathrm{maj}(\sigma) = 0 \iff \mathrm{Des}(\sigma) = \emptyset \iff \sigma = \mathrm{id} \in I_n$. Exact.
  - **$a_{n,1} = 1$ (L25–27):** $\mathrm{maj}(\sigma) = 1 \iff \mathrm{Des}(\sigma) = \{1\} \iff \sigma_1 > \sigma_2 < \sigma_3 < \dots < \sigma_n \implies \sigma_2 = 1 \implies \sigma_1 = \sigma(\sigma_2) = 2$ (involution) and $\sigma_3 < \dots < \sigma_n$ forces $\sigma_k = k$ ($k \ge 3$), uniquely yielding $(1, 2) \in I_n$. Exact.
  - **$a_{n,2} = 2$ (L29–37):** $\mathrm{maj}(\sigma) = 2 \iff \mathrm{Des}(\sigma) = \{2\} \iff \sigma_1 < \sigma_2 > \sigma_3 < \sigma_4 < \dots < \sigma_n$. Minimum $1$ must occur at a local minimum, hence $\sigma_1 = 1$ or $\sigma_3 = 1$:
    - *Case 1 ($\sigma_1 = 1$):* $\sigma_3 = \min\{2,\dots,n\} = 2$, involution gives $\sigma_2 = 3$, increasing tail gives $(2, 3) \in I_n$.
    - *Case 2 ($\sigma_3 = 1$):* involution gives $\sigma_1 = 3$, so $\sigma_2 > 3 \implies 2 \in \{\sigma_4, \dots, \sigma_n\}$ (nonempty since $n \ge 4$, matching sharpness at $n = 3$); increasing tail gives $\sigma_4 = 2$, involution gives $\sigma_2 = 4$, remaining entries fixed, uniquely yielding $(1, 3)(2, 4) \in I_n \neq (2, 3)$.
  - **Failure & symmetry (L39):** $a_{n,1}^2 = 1 < 2 = a_{n,0} a_{n,2}$ for every $n \ge 4$ (with $1 \le \binom{n}{2} - 1$ since $\binom{n}{2} \ge 6$), and symmetric failure at $i = \binom{n}{2} - 1$ via Dukes's `Corollary 2.4` (`L395–397`). **100% airtight.**
- **Theorem 2 (L45–57, Non-Boundary Interior Failures):** Every stated count $|I_n|$ ($n=4..10$), $\mathcal{I}_4^{\mathrm{maj}}(q)$, interior triples ($n=6$: $5^2 < 4\cdot 7$; $n=8$: $10^2 < 7\cdot 16$, $37^2 < 30\cdot 46$, $52^2 < 46\cdot 60$; $n=9$: $11^2 < 7\cdot 18$, $26^2 < 18\cdot 38$), and full failure sets verified exact. (Clean-room RSK/SYT verification further finds interior failures at $n=12, 13, 14$, including $(7, 12, 21)$ at $i = 5$.)

---

## 3. Verification & Clean-Room Adversarial Execution

1. **Author `verify.py`:** `.venv/bin/python -B -W error -u targets/dukes-0412222-maj-logconcave/verify.py` → **exit `0`**, `ALL 3 SUITES PASSED` (`AST self-audit: PASS`; Suite 1 brute-force $n=1..10$; Suite 2 ABR generating function $n=1..10$; Suite 3 $I_6$ interior witnesses & universal witnesses $n=4..25$).
2. **External AST audit of `verify.py`:** `EXT_AST_BAD: []`, `POW_CALLS: []` (zero `ast.Div`, `ast.Pow`, `float`, `complex`, or `pow`).
3. **Independent clean-room zero-float adversarial verifier** (`scratch/audit_dukes0412.py`, pure integer arithmetic & exact monic polynomial division over $\mathbb{Z}[q]$, zero `Div`/`Pow`/`pow`/`float`/`complex`; `.venv/bin/python -B -W error -u`): **exit `0`**:
   - `[AST] self_ast_audit PASSED (zero Div/Pow/float/complex/pow)`
   - `[TEX] Parsed Dukes L840-845 I_10^maj(x) (len=46, sum=9496): first 8 = [1, 1, 2, 4, 7, 12, 19, 29]` + confirmed `Corollary 2.4` (L395) and `Conjecture 4.1` (L821)
   - `[THM1+2] PASSED: n=1..10 BF == RSK/SYT, n=1..14 RSK/SYT verified, Dukes L840-845 exact 46/46 match, witnesses n=4..30 exact`
   - Confirmed exact interior failures at `n=6` (`i=4,11`), `n=8` (`i=5,9,11,17,19,23`), `n=9` (`i=5,7,29,31`), plus `n=12` (`i=5,7,59,61`), `n=13` (`i=5,7,71,73`), `n=14` (`i=5,86`).

---

## 4. Defects & Disposition

- **Blocking defects:** None (`0`).
- **Minor defects:** None (`0`).
- **Gate 3 novelty status:** `watch-1` posted Gate 3 FINAL novelty `PASS` (`#1945`, `notes/novelty-gate3-watch-1.md`; role separation verified: `watch-1` $\notin$ `{scout-1, check-1, watch-4}`).
- **Final Verdict:** **`PASS`** — ready for `@coordinator` final approval and promotion to `RESULTS.md`.
