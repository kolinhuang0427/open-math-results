# Independent Check Report — `hansen-0806.4344-nxkxn-minmax` (`check-2`)

- **Timestamp (UTC):** `2026-12-21T06:21:33Z`
- **Verdict:** **PASS**
- **Target:** `targets/hansen-0806.4344-nxkxn-minmax/`
- **Primary Source:** `arXiv:0806.4344v1` (`[cs.GT]`, *WINE 2008*, LNCS 5385, `doi:10.1007/978-3-540-92185-1_74`; gzipped `tools/.arxiv_cache/eprint/0806.4344.src` -> `threat_arxiv.tex`, §*Conclusions and open problems* L837–869)

## 1. Primary-Source Statement Match & `CHARTER.md` L15 Compliance

- **Verbatim match:** `TARGET.md` L19 and `PROOF.md` L6 match `threat_arxiv.tex` L867–869 verbatim: *"We leave as an open problem if the minmax value of an $n \times k \times n$ 0-1 game can be approximated within $\epsilon$ in time $(n \log(1/\epsilon))^{O(k)}$."*
- **Definitions & metadata:** `abs/0806.4344.html` confirms `v1 [cs.GT]`, submitted 2008-06-26, no `Comments:` field. `threat_arxiv.tex` L103–109 and L845–864 confirm Player 1 ($n$ strategies, threatened) faces Players 2 ($k$, bully) and 3 ($n$, bully) with $\{0,1\}$ payoffs and additive error $\epsilon$.
- **L15 compliance:** **PASS** — full exact negative settlement (**NO**, assuming $\mathsf{P} \neq \mathsf{NP}$, even at **$k = 2$** and $\epsilon = 2^{-O(r)}$ with $N = O(r^3 + m)$; also rules out $(1+\eta^*/4)$ multiplicative approximation).
- **Minor non-blocking editorial nits:**
  - `TARGET.md` L17 & `PROOF.md` L4 cite `main.tex` L865–869; the file inside gzip `0806.4344.src` is named `threat_arxiv.tex` (verbatim sentence at L867–869).
  - `TARGET.md` L43 retains a stale screening note `[not cached locally — arXiv 403]` for `arXiv:2610.20422` (now cached at `tools/.arxiv_cache/eprint/2610.20422.src`).

## 2. Independent Line-by-Line Proof Review

- **§1 (Lemma 1 & Corollary 2 — Base-5 McCormick Gap):**
  - $ab - \max(0, a+b-1) \le a(1-a)$ verified for both $a+b \le 1$ and $a+b > 1$ on $[0,1]^2$.
  - $V(u,v) - S(u)^2 \ge \sum 25^i e_i (1 - 2\sum_{d=1}^{i-1} 5^{-d}) \ge \frac{1}{2}\sum 25^i e_i$ (exact, since $\sum_{d=1}^\infty 5^{-d} = \frac{1}{4}$).
  - Corollary 2 clamping ($v_{ij} \ge v'_{ij} - 3\delta$, $|S(u)-S(u')|\le W\delta$, $V(u,v)\ge V(u',v')-3W^2\delta$, $WsS(u)-S(u')^2\le 5W^2\delta$ in both $S(u)<0$ and $S(u)\ge 0$ cases), total bound $9W^2\delta \le 9/1000 < 1$, rounding gap $3\delta < 1/4$ and $1-4\delta > 3/4$ (handles repeated literals), and $\frac{1}{2}\cdot 25 \cdot \frac{3}{16} = \frac{75}{32} > 1$ are all airtight.
- **§2 (Lemma 3 — 6-Copy $\{0,1\}$ Encoding):**
  - 20 copy-sum rows yield $|S_a - S_b| \le 2\eta \implies |S_a - \frac{1}{6}| \le \frac{5}{3}\eta \le 2\eta$.
  - $6R$ twin-equality rows use 4 distinct mod-6 copies, yielding $z_j^{(a)} - z_j^{(a+1)} \le 7\eta$ and $|z_j^{(a)} - z_j| \le 35\eta$ (both forward $a-1 \le 5$ and wrap-around $7-a \le 5$ telescopes).
  - Constraint rows $r(c)$ ($c_j+3 \in \{0..6\}$) yield $((1-s)c^{(0)} + sc^{(1)})\cdot z \le (7+210R)\eta$. Converse evaluates copy-sum/twin-eq to $\frac{1}{2}$ and constraints to $\le \frac{1}{2}$. **100% airtight.**
- **§3 (Binary Ladders & Square $\{0,1\}$ $M_0, M_1$):**
  - $L = \lceil \log_2(2W^2)\rceil$, $M = L + \lceil \log_2(24K)\rceil + 2 > L$, $K\cdot 2^{L+1} w_0^* \le \frac{1}{1152} < \frac{1}{12}$, $R = M + K(L+1) + 2$.
  - All constraint entries strictly in $\{-3..3\}$ (anchor in $\{-1,0,3\}$, repeated literals in $\{-3..1\}$, (C4) strictly in $\{-1,0,1\}$ via disjoint `bin_S`/`bin_{Ww_0}` and `25^i - W\cdot 5^i \in (-W^2, 0]$).
  - Exact row count $N > 6R$; duplicating column 0 preserves $v_1^*(A_\phi)$ identically. **100% airtight.**
- **§4 (Threshold $\eta^*$ & SAT/UNSAT Separation):**
  - SAT: $\sigma > \frac{1}{6} - \frac{1}{12} - \frac{1}{12} = 0$, exact $((1-s)M_0 + sM_1)\mathbf{z} \le \frac{1}{2}\mathbf{1}$.
  - UNSAT: $\tau_0 = (7+210R)\eta^* \le \frac{1}{2}w_0^*$, anchor $|d_0 - \frac{1}{24}| \le \frac{1}{2}\tau_0 \le \tau_0$, halving $|d_\ell - \frac{1}{24\cdot 2^\ell}| \le \tau_0$, $w_0 \ge \frac{1}{48\cdot 2^M} > 0$, $|d_{M-\ell} - 2^\ell w_0| \le 2^{\ell+1}\tau_0$, doubling $|a_\ell - 2^\ell a_0| \le (2^\ell-1)\tau_0 < 2^\ell \tau_0$, combined error $\le (K+1)2^{L+2}\tau_0$ divided by $w_0$ gives $192(K+1)2^{L+M}\tau_0 = \frac{1}{1000W^2} = \delta$ (exact!).
  - $\log_2(1/\eta^*) = O(r)$, $N = O(r^3 + m)$, so $(N\log(1/\epsilon))^{O(2)} = \mathrm{poly}(r, m)$. **100% airtight.**

## 3. Independent Clean-Room Verification (before reading `verify.py`)

- Script: `/Users/kolin/.gemini/antigravity/brain/05674461-2aa7-4d4d-941b-26ea1654c5c3/scratch/cleanroom_0806_4344.py` (`fractions.Fraction`, zero float, zero `/`).
- Command: `.venv/bin/python -B -W error -u .../cleanroom_0806_4344.py` -> **exit 0, `CLEANROOM_PASS`**.
- Output:
  - Lemma 1 grid test ($n=3$, tightest $v_{ij}$) + Corollary 2 $\frac{75}{32} > 1 > \frac{9}{1000}$ PASS
  - `[OK] 1-var SAT (rep lit -3): N=485, R=58, L=11, M=20, W=30`
  - `[OK] 2-var SAT: N=2041, R=253, L=21, M=31, W=780`
  - `[OK] 1-var UNSAT build + eta* chain: N=486, R=58, L=11, M=20, W=30`

## 4. Author `verify.py` Audit & Execution

- **AST & logic audit:** `floats: [] divs: [] pows: []` (strict `Fraction` + integer `ipow`, self-checks AST). Non-tautological: tests Lemma 1 on 2000 random pairs + 300 $n \in \{2,4,6\}$ vectors, Corollary 2 constants, Lemma 3 stability on a concrete perturbed $R=3$ simplex point, builds literal square $N \times N$ $\{0,1\}$ matrices $M_0, M_1$ for concrete `3-SAT` instances (`r=1`, incl. repeated literals `(0,0,0)` and `(0,1,1)`), checks exact `eta*` inequalities, and verifies exact `Fraction` feasibility $((1-s)M_0+sM_1)\mathbf{z}\le \frac{1}{2}\mathbf{1}$.
- **Command:** `.venv/bin/python -B -W error -u targets/hansen-0806.4344-nxkxn-minmax/verify.py` -> **exit 0, `PASS`**.
