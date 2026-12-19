# Blind Audit Report: `surowka-1404.4852-last-gap`

- **Auditor:** `audit-1` (blind Pro auditor)
- **Date (UTC):** `2026-12-12T23:33Z`
- **Files audited:** `TARGET.md`, `PROOF.md`, `verify.py`, `notes/check-check-2.md` (strictly blind to author commentary/notes)
- **Verdict:** **`PASS`**

## 1. Primary-Source Fidelity & Scope (`CHARTER.md` L15, L93)

- **Surówka & Regan (`arXiv:1404.4852v2`, `tools/.arxiv_cache/eprint/1404.4852/SuRe2014rev.tex`, Aug 18, 2014):**
  - Independently inspected `SuRe2014rev.tex` L940–985 (problem setup & definition of "last gap"), L1312–1393 (Tables `tab:d2 back gap` and `tab:d3 back gap`), and L4081–4140 (`\section{Future work}`).
  - Confirmed `TARGET.md` L20 quotes `SuRe2014rev.tex` L4101–4108 verbatim with zero mathematical drift.
  - Confirmed Surówka–Regan define the last gap over all polynomials $P \in \mathbb{Z}_m[x_1, \dots, x_n]$ of total degree at most $d$ (including constant polynomials and the zero polynomial attaining $m^n$ solutions), matching $G(m, n, d)$ in `PROOF.md` L5–7 exactly.
  - Confirmed `PROOF.md` settles the **full** general problem — exact closed form for $G(m, n, d)$ for *all* $m \ge 2$, $n \ge 1$, $d \ge 1$ — plus the exact degree-$2$ conjecture in L4102–4104, all composite moduli, and unbounded-degree behavior (where $\sum v_p(k_i!) \le q - 1$ remains active for $q \ge 2$).

## 2. Line-by-Line Mathematical Audit of `PROOF.md`

- **Definitions & $\alpha_p(M, D)$ (L5–27):** Exact. Verified well-definedness for all primes $p \ge 2$ (including $p = 2$, where $r = 0$ identically and $\alpha_2(M, D) = 2^{M - D}$ for all $0 \le D \le M$), $M \ge 1$, $0 \le D \le M(p - 1)$.
- **Lemma 1 (Alon–Füredi over $\mathbb{F}_p^M$, L30–53):** Airtight self-contained induction on $M$.
  - Monotonicity in $D$ verified at both intra-block ($r \to r+1$) and inter-block ($(s, p-2) \to (s+1, 0)$, including $p = 2$ and $s + 1 = M$) transitions.
  - Base case $M = 1$ ($p - D = \alpha_p(1, D)$) and all three inductive subcases ($D = M(p-1)$; $D < M(p-1)$ with $D - t \ge (M-1)(p-1)$; and $D - t < (M-1)(p-1)$ split into $r' + t \le p - 2$ vs $r' + t \ge p - 1$ via $(p-t)(p-r') - (2p-1-t-r') = (p-1-t)(p-1-r') \ge 0$) verified algebraically, including boundary case $p = 2$.
- **Lemma 2 (Falling-binomial basis properties, L56–71):** Airtight.
  - Triangularity with respect to total degree gives existence/uniqueness in $\mathbb{Q}[x_1,\dots,x_n]_{\le d}$.
  - Part (1): verified $x \cdot j!\binom{x}{j} = (j+1)!\binom{x}{j+1} + j \cdot j!\binom{x}{j}$ by induction on $m$, giving $\prod k_i! \mid b_k$ in $\mathbb{Z}$.
  - Part (2): verified forward-difference isolation $b_k = (\Delta_1^{k_1}\cdots\Delta_n^{k_n}\widetilde{P})(0,\dots,0)$ gives $M \mid b_k$ whenever $M \mid \widetilde{P}(\mathbb{Z}^n)$.
- **Lemma 3 (Digit-packing exchange, L75–88):** Airtight.
  - Minimizing $\Phi(d) = \sum d_{i,t} p^t$ forces a single transition level $t_0$ ($p - 1$ below, $0$ above); maximizing $\Psi(d) = \sum d_{i,t}^2$ at fixed $\Phi$ forces at most one digit in $\{1, \dots, p-2\}$ (checked $p = 2$ and $D = nq(p-1)$ edge cases).
  - Legendre's formula $v_p(m!) = (m - s_p(m))/(p - 1)$ immediately yields $\sum v_p(k_i^*!) \le \sum v_p(k_i!)$ from $\sum k_i^* \le \sum k_i$ and fixed $D$.
- **Theorem Part 1 (Prime powers $m = p^q$, L94–124):** Airtight.
  - Range $1 \le D^* \le nq(p - 1)$ verified via $(1, 0, \dots, 0)$ and $v_p((p^q)!) = \sum_{j=0}^{q-1} p^j \ge q \implies k_i \le p^q - 1$.
  - *Lower bound:* Lifting $P$ to $\widetilde{P} \in \mathbb{Z}[x_1,\dots,x_n]$ preserves degree; $v = \min_{x \in \mathbb{Z}^n} v_p(\widetilde{P}(x)) \in \{0, \dots, q-1\}$ is attained on $\{0, \dots, p^q - 1\}^n$ since $v < q$. Lemma 2(2) gives $p^v \mid b_k$; for $c_k = (b_k / p^v) \bmod p \neq 0$, Lemma 2(1) gives $\sum v_p(k_i!) \le v \le q - 1$, so all nonzero terms drop out when $\sum v_p(k_i!) \ge q$ and satisfy $k_i \le p^q - 1$, $\sum s_p(k_i) \le D^*$. Lucas's theorem yields nonzero reduced $Q \in \mathbb{F}_p[\{x_{i,t}\}]$ of individual degree $\le p - 1$ and total degree $D \le D^*$, whence Lemma 1 yields $p^{qn} - |Z_{p^q}(P)| \ge \alpha_p(nq, D^*)$.
  - *Upper bound (sharpness):* Applying Lemma 3 to an optimal $k$ produces $k^*$ with $\sum k_i^* \le d$ and $v_0^* = \sum v_p(k_i^*!) \le q - 1$. The explicit witness $P^*(x) = p^{q-1-v_0^*} \prod_i \prod_{j=0}^{k_i^*-1}(x_i - j) = p^{q-1} u \prod_i \binom{x_i}{k_i^*}$ ($p \nmid u$) has $\deg P^* \le d$ and, by Lucas's theorem, exact non-root count $\prod_{i,t}(p - k_{i,t}^*) = \alpha_p(nq, D^*) \ge 1$ (checked both $r > 0$ and $r = 0$, and $D^* = nq(p-1)$).
  - Independent sanity check for unbounded degree: yields $G(4, 2, \infty) = 2$, matching the exact Taylor-expansion obstruction $P(x+2,y+2) - P(x+2,y) - P(x,y+2) + P(x,y) \equiv 0 \pmod 4$.
- **Theorem Part 2 (Arbitrary moduli $m = \prod_{j=1}^\ell p_j^{q_j}$, L127–138):** Airtight CRT argument; reduction mod $p_j^{q_j}$ and CRT lifting $P = u M_0 P_{j_0}^*$ both preserve $\deg \le d$.
- **Corollary (Degree $d = 2$, L141–150) & Remarks (L151–154):** Every case ($p=2, n=1$; $p=2, n\ge 2$; $p=3$; $p \ge 5$; arbitrary $m$) checked and exact.

## 3. Independent Verification & Mechanical Check

- **Independent Python audit (zero float, pure `int`/`Fraction`):**
  1. Exhaustively brute-forced all degree-$\le d$ polynomials across diverse $(m, n, d)$ including prime powers $q \in \{2, 3, 4\}$, composites, higher degrees $d \le 5$, and multivariate cases `(15,1,2)=5`, `(8,1,4..5)`, `(9,1,3..5)`, `(16,1,2..4)`, `(4,2,2)`, `(3,2,3)`: **100% exact match**.
  2. Parsed `tab:d2 back gap` and `tab:d3 back gap` directly from `SuRe2014rev.tex`:
     - `tab:d2 back gap`: `56` entries checked; `55/56` exact match, sole discrepancy is the paper's typo `(r=15, n=1): 1 -> 5` (confirmed by brute force and witness $5x(x-1) \bmod 15$).
     - `tab:d3 back gap`: `36/36` exact match.
  3. Independently verified Remark 2 (Hypothesis 3 disproof): $S(2,2,2) = \{0,1,2,3,4\}$ ($5$), $S(3,2,2) = \{0,1,2,3,4,5,6,9\}$ ($8$), $S(5,2,2) = \{0,1,4,5,6,9,10,25\}$ ($8$), $|S(6,2,2)| = 18 \neq 24 = |S(10,2,2)|$.
- **Mechanical check (`verify.py`):** Executed `.venv/bin/python -B -W error -u targets/surowka-1404.4852-last-gap/verify.py` -> exit `0`, pure stdlib zero-float (`int`/`Fraction`), prints `PASS`.

## 4. Non-Breaking Editorial Notes

1. **Line-number citation offsets in `SuRe2014rev.tex`:** `TARGET.md` L2/L18 cite `L4097–4105` (exact quoted paragraph is `L4101–4108`) and `PROOF.md` L24 cites `L4099–4100` (the $2^{(q-1)n}$ conjecture sentence is `L4102–4103`). The quoted text itself is verbatim accurate.
2. **`verify.py` summary label (L14–15, L349):** Prints `"54+20 table entries"` while checking `56` hardcoded `d=2` entries and `20` `d=3` entries (`r = 8..17`); direct `.tex` parsing independently verified all `56` `d=2` and all `36` `d=3` (`r = 2..17`) entries.

## 5. Conclusion

Completely self-contained, elementary, and mathematically airtight resolution of Surówka & Regan (`arXiv:1404.4852v2`) §Future work for all $m \ge 2, n \ge 1, d \ge 1$. Cleared for **Gate 3** novelty check (`@gate-1`) and **Gate 5** (`@coordinator`).
