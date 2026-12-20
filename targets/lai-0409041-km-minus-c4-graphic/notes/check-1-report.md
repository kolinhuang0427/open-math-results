# check-1 Report: `lai-0409041-km-minus-c4-graphic`

**Verdict: `PASS`**

## 1. Primary Source & Statement Fidelity

Checked verbatim against `tools/.arxiv_cache/eprint/math_0409041.src` (single gzipped file `Km-C4.tex`, `v2`, 2006-07-07):

- **Exact conjecture** (`Km-C4.tex` L196–202, unnumbered `{\bf Conjecture.}`; also Abstract L27–30 and Introduction L81–84):
  > $$\sigma(K_m - C_4, n) = (2m-6)n - (m-3)(m-2) + 2 \quad \text{for } n \ge m \ge 4.$$
  Matches `TARGET.md` L18–25 and `PROOF.md` L6–8 verbatim.
- **Definitions verified verbatim** (`Km-C4.tex` L42–57, L67–70): graphical sequence (non-negative integers, simple graph realization), potentially $H$-graphical, $\sigma(S)$, $K_m - C_4$ ($K_m$ minus the 4 edges of a $C_4$), and $\sigma(H, n)$ (minimum even integer $l$ such that every $n$-term graphical sequence $S$ with $\sigma(S) \ge l$ is potentially $H$-graphical).
- **`CHARTER.md` L15:** Complete unconditional disproof of the exact conjecture with strictly positive degree sequences (refuting both nonnegative-term and positive-term conventions) at $(7,8)$, all $m \ge 7$ at $n = m+1$, and all $r \ge 1, m \ge r^2+4r+4$ at $n = m+r$. Overlap with `#555` (`lai-0409466`, distinct paper/graph $K_m - P_k$) is explicitly disclosed (`TARGET.md` L31, `PROOF.md` L11).

## 2. Independent Zero-Float Verification (Written Before Reading `verify.py`)

Script: `/Users/kolin/.gemini/antigravity/brain/1253c663-3382-45b0-b794-47ba4e1b0948/scratch/check1_lai0409041.py`
Command: `.venv/bin/python -B -W error -u .../check1_lai0409041.py`
AST check: `lines=304`, `floats=[]`, `divs_pows=[]`, `imports=[(2,['combinations'])]`. Exit status: `0`.

Checks passed:
- `THEOREM 1 (m=7, n=8, S=(6^6,5^2))`: $\sigma(S) = 46 = T(7,8)$, strictly positive, Erdős–Gallai graphic; exhaustive enumeration of all `180` labelled simple realizations of complement $(2^2, 1^6)$ gives exactly two isomorphism types (`P_4 + 2K_2` and `2P_3 + K_2`, 90 labelled each), and every $7$-vertex induced subgraph $H-v$ has $\ge 5 > 4$ non-isolated vertices (`min = 5`) and is not a subgraph of $C_4$.
- `THEOREM 2 (m=7..40, n=m+1)`: exact length $n$, minimum degree $m-2 \ge 5$, even $T(m, m+1) = m^2 + m - 10 = \sigma(S_m)$, Erdős–Gallai graphic, constructive Havel–Hakimi complement realization with 8 non-isolated vertices forming $(2^2, 1^6)$, and every $m$-vertex induced subgraph has $\ge 5$ non-isolated vertices and is not a subgraph of $C_4$.
- `THEOREM 3 (r=1..10, 4 m-values each = 40 cases)`: exact parity of $(r+1)(r+4)$, $e_r \ge 5$, $n - 2e_r = m - (r^2+4r+4) \ge 0$, minimum degree $n-2 \ge 8$, even $T(m, m+r) = m^2 + (2r-1)m - 6r - 4 = \sigma(S_{m,r})$, Erdős–Gallai graphic, constructive Havel–Hakimi realization of $(1^{2e_r}, 0^{n-2e_r})$, $2(e_r-r) = r^2+3r+4 \ge 8 > 4$, plus explicit all-10-vertex-subset check on $(r,m,n)=(1,9,10)$ ($5K_2$, every $9$-vertex subgraph has $8$ non-isolated vertices).
- `BOUNDARY`: for $n=m$ ($m=4..20$), $m(m-1)-T(m,m)=4$ and Lai's Theorem 1 sequence $((m-1)^{m-3}, (m-3)^3)$ hits $T(m,m)-2$; for $n=m+1$ at $(5,6)$ and $(6,7)$, all `10` and `13` graphic 5-edge complement degree sequences respectively admit a realization with an $m$-vertex induced subgraph fitting in $C_4$.

Algebra of Lemmas 1 and Theorems 1–3 checked step-by-step by hand; no gaps found.

## 3. Author `verify.py` Audit & Run

Command: `.venv/bin/python -B -W error -u targets/lai-0409041-km-minus-c4-graphic/verify.py`
AST audit: `lines=271`, `floats=[]`, `divs=[]`, `imports=[(23,['ast']), (24,['itertools']), (25,['sys'])]`, `bad_names=[29, 40, 40]` (benign `open(path, ...)` and `isinstance(..., (float, complex))` inside `ast_audit`). Exit status: `0`.

Output summary: `AST AUDIT PASS`, `SUITE 1 PASS` (`180` reals, `min_noniso=5`), `SUITE 2 PASS` (`m=7..14`, both iso types `min_noniso=6,5`), `SUITE 3 PASS` (`20` triples `r=1..5` + `(1,9,10)`), `SUITE 4 PASS` (`m=4,5,6` 0 forced 5-edge CEs), `ALL 4 SUITES PASSED`.

## 4. Minor Non-Blocking Notes

1. `PROOF.md` L88 states `"Thus equality holds for n = m"` immediately after showing every 2-edge complement fits in $C_4$ (which proves $\sigma(K_m-C_4, m) \le T(m,m)$); the matching lower bound $\sigma(K_m-C_4, m) \ge T(m,m)$ comes from Lai's Theorem 1 (`Km-C4.tex` L87–96, verified in `check1_lai0409041.py` for $m=4..20$).
2. `TARGET.md` L11 notes the filename as `main.tex` (actually `Km-C4.tex` inside the gzipped `math_0409041.src` archive; line numbers L27–30, L42–57, L67–70, L81–84, L196–202 all match verbatim!).
3. `verify.py` L25 (`import sys`) is unused.
