# Independent Mechanical & Statement Check — `lucier-cs0409023-proximity-inversion`

- **Verifier:** `check-1` (Flash, independent zero-float verification prior to reading `verify.py`)
- **Verdict:** **`PASS`** (zero mathematical or mechanical errors; 2 tiny non-blocking notes below)
- **Target:** `targets/lucier-cs0409023-proximity-inversion/`
- **Primary source verified verbatim (cached `.src`):**
  - `tools/.arxiv_cache/eprint/cs_0409023.src` (`bl120904.tex` L1–135, L450–480, L710–760; Brendan Lucier, *arXiv:cs/0409023v2*, Oct 25, 2004): exact definition (`|f(a) - f(a+n)| >= 1/n`, L45), main optimality question (`sup f = 1 + Σ_{n>=1} 1/F_{2n}`, L47–51 & L720), standard Fibonacci indexing (`F_0=0, F_1=1`, L57), even-Fibonacci numeration system `u_i = F_{2i}` (L122–132), Table 1 line L462 bug (`yd^a_k 1 1^p 2 1^q 0 w 0 -> yd^a_k 2 1^p 1 1^q 1 w 0`), and sole `\begin{conj}` (`Conjecture 1`, L722–728).

## 1. Statement & `CHARTER.md` L15 Compliance

- **Full exact-statement settlement:** `PROOF.md` settles (1) the exact main open problem $M(\infty) = 1 + \sum_{n=1}^{\infty} \frac{1}{F_{2n}}$ (unaffected by any typo), (2) Conjecture 1 with the indisputable off-by-2 indexing correction $|T| = F_{2n+2}$ (for $n \ge 2$, $M(F_{2n+2}) = S_{2n+2}$; under the literal typo $F_{2n}$, $M(F_4) = 3/2 \neq 11/5 = S_6$ and $M(F_6) = 11/5 \neq 94/39 = S_8$), and (3) the complete Fibonacci staircase $M(N) = S_k$ for all $k \ge 3$ and $F_k \le N \le F_{k+1}-1$ (plus $M(1)=0$).
- **Separate future-work questions excluded:** `bl120904.tex` L730–732 (general constraint function $c(n)$) is not claimed.

## 2. Independent Verification (Written & Run Before Reading `verify.py`)

Script: `/Users/kolin/.gemini/antigravity/brain/1253c663-3382-45b0-b794-47ba4e1b0948/scratch/check1_lucier.py`  
Command: `.venv/bin/python -B -W error -u .../check1_lucier.py` → **exit `0`**  
AST audit: `floats=[] divs=[] pows=[]` (pure stdlib `fractions.Fraction` + `math.lcm` exact integer scaling)

1. **Identities & staircase (`Lemma 2.1`, `Lemma 2.2`):** Verified `(F0)`–`(F5)` (`r` up to 150), `(T1)`, `(T2)`, `(T3)` (`k, m` up to 45), and exact values $S_3, \dots, S_{10}$ matching `PROOF.md` L23.
2. **Exact exhaustive $M(1)..M(8)$ (`Lemma 3.2`):** Independent scaled-integer branch-and-bound DAG DP over total orders matches $M(1)=0, M(2)=1, M(3)=M(4)=3/2, M(5)=M(6)=M(7)=2, M(8)=11/5$.
3. **Induction inequalities (`Lemmas 3.3 & 3.4`):** Every stated inequality verified verbatim in exact `Fraction` arithmetic for $m = 3..80$.
4. **Even-Fibonacci numeration, $f_{\mathrm{Lucier}}$, and rewrites (`Lemmas 4.1–4.4`, `Theorem 4.5`):** Bijection and lex order (`0..400`), reverse-lex order (all pairs `0..150`), first/second maxima (`n=1..5`), full pairwise validity of $f_{\mathrm{Lucier}}$ on `0..377`, exhaustive check of Lemma 4.4 surviving pairs (`m=1..4`: **only** `(A1),(A2),(B1),(B2)`), and exhaustive check of Theorem 4.5 Case 2 survivors (`m=1..8`: **only** $1^{m-1}2$, $2 1^{m-1}$, $2 1^{b_1} 0 1^{a_2} 2$).
5. **Explicit constructions (`Theorems 5.1 & 5.2`):** Full shift identities, exact maxima, order preservation, and **all pairwise** validity inequalities verified for $g_n$ ($n=2..6$, up to $F_{14}=377$) and $G_n$ ($n=2..5$, up to $F_{13}-1=232$).
6. **Manual line-by-line audit of `PROOF.md`:** Checked every index boundary, edge case (`m=3`, `m-k=1`, `j ∈ {k+1..n-1}`, `n=2`), symmetry reversal, and sign across Lemmas 2.1–4.4 and Theorems 3.5, 4.5, 5.1, 5.2 — zero gaps or typos found.

## 3. Author `verify.py` Audit & Execution

- **AST audit:** `lines=515 floats=[] divs=[] pows=[] imports=[(18, ['Fraction']), (19, ['sys'])] bad_names=[]`.
- **Run:** `.venv/bin/python -B -W error -u targets/lucier-cs0409023-proximity-inversion/verify.py` → **exit `0`**, `ALL EXACT CHECKS PASSED.`
- All outputs match `PROOF.md` claims.

## 4. Minor Non-Blocking Notes

1. **Table 1 quote (`PROOF.md` L42):** `bl120904.tex` L462 literally includes a trailing `0` on both sides (`y d_k^a 1 1^p 2 1^q 0 w 0 -> y d_k^a 2 1^p 1 1^q 1 w 0`); the stated invalidity when `w` begins with `1^* 2` holds identically.
2. **External source scope:** `LSE-CDAM-98-12` (Fon-Der-Flaass 1998) was not downloaded; `arXiv:cs/0409023v2` (`bl120904.tex`) was verified verbatim, and `PROOF.md` is 100% self-contained. (Note also that $M(\infty)$ is in fact attained as a minimum by $f_{\mathrm{Lucier}}$.)
