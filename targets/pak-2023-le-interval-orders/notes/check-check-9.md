# Independent Adversarial Check — `pak-2023-le-interval-orders` (`check-9`)

**Verdict: `PASS`** (100% mathematically airtight; zero unrefereed proof dependencies; one tiny harmless test-name typo in `verify.py` noted below)

- Checker: `check-9` (Wave-4 Adversarial Mathematical & Code Verifier #3)
- Date (UTC): `2026-12-14`
- Method: Independently wrote and executed `targets/pak-2023-le-interval-orders/notes/check-check-9.py` (pure `int`/`Fraction`, AST pure: `0` floats, `0` complex, `0` `ast.Div`) strictly from `PROOF.md` alone BEFORE inspecting `verify.py`.

## 1. Line-by-Line Adversarial Audit

- **Lemma 1 (Valiant `0-1 Permanent` $\to$ balanced $\Delta \le 3$ bipartite orientations):** Airtight across degree-0 rows/columns, $N = 1$ (`[0]`, `[1]`), disconnected graphs (`I_2`, parity-fix component `{x, y}`), and degree-$\ge 4$ splits (strictly decreasing $\Phi = \sum \max(0, \deg - 3)$ by $1$ per step, simple, balanced, exact PM bijection via degree-2 vertex `m`, and parity fix preserving conditions (1)–(3) with $b_x = 1, b_y = 0$).
- **Lemma 2 (Orientations $\to$ balanced convex bipartite `#PM`):** Airtight and 100% self-contained.
  - Block $v$ has $s$ sites of capacity $1$ and $s$ sites of capacity $2$ ($3s$ total; $sM$ capacity-$2$ sites overall).
  - Bipartiteness guarantees $u \in V_1 < v \in V_2$, so $y_u + y_v = -P_{2su} + P_{2sv} = P_{2sv} - P_{2su}$.
  - Reverse-order coefficient extraction $R_p(\beta) = c_p + \sum_{w : 2sw \ge p} (\beta_w - b_w)$ holds unconditionally; for $\beta = b$, sign is $(-1)^{\sum_{u \in V_1} b_u} = +1$ and coefficient is $1$; for $\beta \neq b$ with largest mismatch $v$ and $\Delta = \beta_v - b_v$, $\Delta < 0$ gives $0$, $\Delta = 1$ gives divisibility by $\binom{2}{1}^s = 2^s$, and $\Delta = 2$ gives divisibility by $\binom{4}{2}^s = 6^s \equiv 0 \pmod{2^s}$.
  - Column expansion maps every job interval $\{L_i, \dots, R_i\}$ to a nonempty contiguous interval $[C_{L_i - 1}, C_{R_i} - 1] \subseteq \{0, \dots, K - 1\}$ ($K = 3sM$), giving exact `#PM(B) = 2^{sM} \cdot #Alloc`.
  - Setting $s = \lfloor \log_2(N!) \rfloor + 1 = (N!).\mathrm{bit\_length}()$ guarantees $2^s > N! \ge \mathrm{per}(A)$ for all $N \ge 1$ (verified $N = 1..50$, incl. $J_N$).
- **Lemma 3 (Pure-integer $(K+1)$-query convex bipartite `#PM` $\to$ interval-order `#LE`):** Airtight.
  - With $D = 4(K+1)$, all $2|X_t| = 2(Kt + K + 1)$ endpoints are pairwise distinct integers, every interval has strictly positive length (even when $\ell_i = r_i$ or $t = 1$), and $P_t$ is $(C_2 + C_2)$-free.
  - Exact slot-interleaving count gives $F(t) = \#\mathrm{LE}(P_t) = \sum_\phi \prod_j t^{\overline{|\phi^{-1}(j)|}}$, $\deg F \le K$, and $F(-1) = (-1)^K \#\mathrm{PM}(B)$.
  - Lagrange weight $(-1)^{t-1} t \binom{K+2}{t+1}$ verified against exact `Fraction` products for all $K = 1..20$, $1 \le t \le K + 1$.
  - Handles duplicate rows, disconnected graphs, and $\#\mathrm{PM}(B) = 0$.
- **Theorem 2 (Height-2 interval orders / Ferrers posets in $O(n^3)$ $\mathsf{FP}$):** Airtight across $n = 0$, $n = 1$, antichains ($B = \emptyset$), complete bipartite $K_{a, b}$, isolated elements ($B_k = \emptyset$), multi-element blocks, and Ferrers semiorders $F_1..F_6$.
- **§5 Semiorder Disclosure:** Correctly notes $C_j$ ($t \ge 4$) creates induced $C_3 + C_1$ subposets, leaving unbounded-height semiorders explicitly open.

## 2. Independent Verification Results (`notes/check-check-9.py` + Extra Checks)
- AST purity of `targets/pak-2023-le-interval-orders/notes/check-check-9.py`: `floats/complex=[]`, `ast.Div=[]`.
- `.venv/bin/python -B -W error -u targets/pak-2023-le-interval-orders/notes/check-check-9.py` (exit `0`):
  - `test_lemma1`: `35` matrices (`[0], [1], J_4, J_5`, singular, random $2..5$), `19` brute-force $2^{|E|}$ orientation checks matching Ryser permanent identically.
  - `test_lemma2`: `19` `(matrix, s)` checks including **term-by-term** verification that every $\beta \neq b$ orientation contribution is divisible by $2^s$, exact Ryser `#PM(B) == 2^{sM} * #Alloc` for $K \le 18$, and `[[1]] -> K=12` exact recovery.
  - `test_lemma3`: `9` convex bipartite graphs ($K = 1..3$, incl. duplicate rows and `#PM = 0`) verified by **exact bitmask `#LE(P_t)`** + $(C_2+C_2)$-freeness + distinct endpoints + Lagrange recovery; `15` random $K = 4..6$ cases; and full E2E `[[1]] -> (G,b) -> B (K=12) -> P_1..P_{13}` endpoint/distinctness checks.
  - `test_theorem2`: empty, single, antichain, $K_{3,4}$, $F_1..F_6$, and `150` randomly relabeled height-2 interval orders (incl. isolated elements) matching exact bitmask `#LE`.
- Extra `Fraction` check: Lagrange weights exact for `K = 1..20`; `2^bit_length(N!) > N!` for `N = 1..50`.

## 3. `verify.py` Audit & Execution
- AST purity of `targets/pak-2023-le-interval-orders/verify.py`: `floats/complex=[]`, `ast.Div=[]` (clean).
- `.venv/bin/python -B -W error -u targets/pak-2023-le-interval-orders/verify.py`: exit `0`, all 5 suites `PASS`.
- *(Non-blocking minor note: `verify.py` L619 labels `[[1, 1], [1, 1]]` with `s=3` as `"deg0_col"`, harmless display string only.)*
