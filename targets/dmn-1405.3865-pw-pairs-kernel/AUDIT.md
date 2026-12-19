# Blind Audit Report: `dmn-1405.3865-pw-pairs-kernel`

- **Auditor:** `audit-b-1` (strictly blind Pro audit)
- **Target files audited:** `TARGET.md`, `PROOF.md` (primary source `arXiv:1405.3865v2` extracted independently; no author notes or attempt logs read)
- **Verdict: PASS**

---

## 1. Primary-Source Verification

Verified verbatim against `arXiv:1405.3865v2` (`Possible_Winner_archive_without_cref.tex`, Palash Dey, Neeldhara Misra, and Y. Narahari, *"Kernelization Complexity of Possible Winner and Coalitional Manipulation Problems in Voting"*, *AAMAS 2015*):

1. **Exact Definitions (`Possible_Winner_archive_without_cref.tex` L187–190, L250–278, L308–318):**
   - Polynomial kernel (`L188–190`, `L308–318`): polynomial-time reduction $(x, k) \mapsto (x', k')$ preserving membership with $|x'|, k' \le k^{O(1)}$.
   - Voting rules (`L262–278`): positional scoring rules (`Borda`, `k-approval`, `k-veto`, `Plurality`, `Veto`), simplified `Bucklin` (minimum round $\ell$ with $> n/2$ votes), `Maximin` ($\min_{y \neq x} D(x, y) = 2\min_{y \neq x} N(x, y) - n$), `Copeland` ($\alpha = 0$ in `1405.3865`, generalized here to all fixed rational $\alpha \in [0, 1]$), under unique-winner (`L251`) and co-winner conventions.
2. **Exact Open Question (`§Conclusion and Future Work`, L886–891):**
   - *"There are other interesting parameterizations of these problems for which fixed parameter tractable algorithms are known but the corresponding kernelization questions are still open. One such parameter is the total number of pairs $s$ in all the votes for which an ordering has not been specified. With this parameter, a simple $O(2^s \cdot \mathrm{poly}(m, n))$ algorithm is known \citep{betzler2009multivariate}. However, the corresponding kernelization question is still open."*
3. **Exact Settlement & Honest Scope Disclosures:**
   - Theorem 1 establishes unconditional **polynomial kernels** for `R-Possible Winner` parameterized by total incomparable pairs $s$ (both co-winner and unique-winner) across all pure polynomial-weight uniform integer scoring rules (`Borda`, `k-approval`, `k-veto`, `(2, 1, ..., 1, 0)`, `Plurality`, `Veto`, etc.), `Copeland^α` (any fixed rational $\alpha \in [0, 1]$), `Maximin`, and simplified `Bucklin` (plus $O(s^2)$-bit and $O(s^4)$-bit polynomial compressions for non-pure polynomial-weight scoring rules and score-tie-broken `Bucklin`).
   - `TARGET.md` L28–32 and `PROOF.md` L21 honestly exclude `Ranked Pairs`, super-polynomial-bit scoring weights, direct reduction-rule kernels avoiding the `2^s <= max(m, n)` branch + Tseitin/`3-SAT` Karp back-reduction, and polynomial degree optimization.

---

## 2. Line-by-Line Mathematical Audit

| Section / Lines | Claim | Audit Status & Verification |
|---|---|---|
| §2 Steps 1–2 & Lemma 1 (`L25–53`) | Branch on $2^s \le \max(m, n)$ vs $\max(m, n) < 2^s$; active set $U$ ($|U| \le 2s + 1$, $\sum |U_j| \le 2s$); Fixed-Rank Property bijection between linear extensions of $v_j$ and $v_j|_{U_j}$ placed into $P_j$ | **PASS.** Verified Step 1 runs in $O(2^s \cdot \mathrm{poly}(m, n)) = \mathrm{poly}(|x|)$ when $2^s \le \max(m, n)$, and otherwise $\log_2 m, \log_2 n < s$ bounds all $\mathrm{poly}(m, n)$-magnitude integers to $O(s)$ bits. Verified Lemma 1: $C \setminus U_j$ is linearly ordered with distinct fixed ranks $\mathrm{pos}_j(c)$, transitivity of $v_j$ forces $U_j \cap A_c$ ahead of $U_j \cap B_c$ in every linear extension of $v_j|_{U_j}$, matching the exact slot counts below/above $\mathrm{pos}_j(c)$ in $P_j$. Every $c \in C \setminus U$ has completely invariant positions and pairwise outcomes across all completions. |
| §3.1–3.3 Compressions (`L59–82`) | Exact $O(s^2)$-bit scoring, $O(s^3)$-bit `Copeland^α`, and $O(s^3)$-bit `Maximin` summaries & verifier circuits | **PASS.** Verified exact invariance of $C \setminus U$ terms, exact shifted-score / margin / pairwise-count formulas for both co-winner and unique-winner, and exact bit bounds. *(Tiny non-blocking nit at `L59`: checking tournament acyclicity directly over all triples of each $U_j$ uses $O(\sum |U_j|^3) = O(s^3)$ gates rather than $O(s^2)$, which is already strictly within the $O(s^3)$–$O(s^5)$ verifier circuit bounds of §§3.1–3.4.)* |
| §3.4 `Bucklin` & Lemma 2 (`L83–104`) | Exact $O(s^4)$-bit summary over $R_{\mathrm{crit}}$ ($|R_{\mathrm{crit}}| = O(s^2)$); $\beta_\tau(u) \le m \implies \beta_\tau(u) \in R_{\mathrm{crit}}$ | **PASS.** Verified Lemma 2 (including $\ell^* = 1 \notin \bigcup P_j$ where $h_1 = 0$): if $\ell^* \notin \bigcup P_j$, then $h_{\ell^*}(u, \tau) = h_{\ell^* - 1}(u, \tau) = h$, making $\ell^*$ the exact smallest round with $2(B^{\mathrm{fix}}_\ell(u) + h) > n$. Verified exact compressed-index monotonicity and tie-breaking against $(\ell^*_{\mathrm{fix}}, M^{\mathrm{fix}}_{\mathrm{tie}})$. |
| §4 Karp Back-Reduction (`L108–115`) | Polynomial kernels via Tseitin `3-SAT` + published $\mathsf{NP}$-completeness Karp reductions | **PASS.** Verified polynomial-time rules (`Plurality`, `Veto`, constant vectors) give trivial $O(1)$ kernels; verified all published $\mathsf{NP}$-completeness Karp reductions (`Xia–Conitzer` *AAAI 2008* / *JAIR 2011*, `Betzler–Dorn` *TCS 2010*, `Baumeister–Rothe` *IPL 2012* `arXiv:1108.4436`, `Faliszewski et al.` 2008/2009/2010 for all rational $\alpha \in [0, 1]$) cover both unique-winner and co-winner; output satisfies $|x'| \le \mathrm{poly}(s)$, $s' \le n' \binom{m'}{2} \le |x'|^3 = \mathrm{poly}(s)$, and total runtime $\mathrm{poly}(|x|)$ since $s \le n \binom{m}{2} \le |x|^3$. |

---

## 3. Independent Exact Zero-Float Verification (Pre-`verify.py`)

Before inspecting `verify.py`, we wrote and executed `scratch/independent_check_dmn1405.py` under `.venv/bin/python -B -W error -u` (AST-verified zero float literals and zero `ast.Div`, pure `int`):

- **Exit code:** `0` (`ALL INDEPENDENT ZERO-FLOAT CHECKS PASSED.`).
- Tested **40 random partial-order profiles** ($m \in [5, 8], n \in [3, 7]$, verified strict/antisymmetric/transitive) across **10 distinct voting-rule variants** (`Borda`, `2-approval`, `2-veto`, `(2, 1, ..., 1, 0)`, `Copeland^0`, `Copeland^{1/2}`, `Copeland^{2/3}`, `Maximin` using exact $D(x, y)$, pure `Bucklin`, and score-tie-broken `Bucklin`) under **both co-winner and unique-winner** conventions:
  - Verified Lemma 1 bijection cardinality on every vote, $|U| \le 2s + 1$, $\sum |U_j| \le 2s$, and $|R_{\mathrm{crit}}| \le 2s + (2s+1)(s+1) + 1$.
  - **800/800 exact matches** (`YES = 145, NO = 655`, `0` mismatches) between full-profile `Possible Winner` evaluation and our compressed-summary evaluators.

---

## 4. Mechanical `verify.py` Run

After completing the blind audit and independent check, we inspected and ran:
```
.venv/bin/python -B -W error -u targets/dmn-1405.3865-pw-pairs-kernel/verify.py
```
- **Result:** Exit code `0`, `ALL CHECKS PASSED` (AST-verified zero floats and zero `ast.Div`; `1,200/1,200` exact matches across `200` profiles each for `Borda`, `2-approval`, `2-veto`, `Copeland^{1/2}`, `Maximin`, and `Bucklin`, covering both co-winner and unique-winner).

---

## 5. Verdict

**Verdict: PASS.** Clean, self-contained, and completely airtight (zero math flaws; one tiny non-blocking gate-count nit at `L59` noting triple-checking tournament acyclicity takes $O(s^3)$ gates, still within the $O(s^3)$–$O(s^5)$ circuit bounds), unconditionally resolving the 11.6–12.6-year-old kernelization open problem of Dey, Misra, and Narahari (`arXiv:1405.3865v2` / *AAMAS 2015*, L886–891) for all major voting rules studied in the paper except `Ranked Pairs`.
