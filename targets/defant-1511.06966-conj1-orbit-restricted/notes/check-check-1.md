# Gate 1 Independent Check — `defant-1511.06966-conj1-orbit-restricted` (`check-1`)

**Verdict: `PASS`** (no blocking defects; 2 tiny optional polishes below).

## 1. Primary-Source Statement Match & `CHARTER.md` L15 Compliance
- **arXiv fetch (`tools/arxiv_fetch.py`):** Fetched `1511.06966v4` (`abs` + `eprint`, latest `2018-05-24`, `v1` `2015-11-22`, `Subjects: Combinatorics (math.CO) ; Dynamical Systems (math.DS)`, `Comments: 18 pages, 2 figures, 2 tables`, no `Journal-ref:` on abs) and `1511.06966v1` (`abs` + `eprint`). Extracted `Toggles_and_SDS_Discrete_Math.tex` (`v4`) and `SDS_Stuff_2_Edit.tex` (`v1`).
- **DOI CSL-JSON (`doi.org/10.1016/j.disc.2018.05.018`):** HTTP `200`; Colin Defant, *"Flexible toggles and symmetric invertible asynchronous elementary cellular automata"*, *Discrete Mathematics* **341**(9):2367–2379 (`2018-09`).
- **Verbatim match (`Toggles_and_SDS_Discrete_Math.tex`):**
  - §5 `\ref{Conj1}` and surrounding paragraph (L372–376): **exact verbatim match** in `TARGET.md` L29–33.
  - Supporting definitions: `C_n` (L71), standing assumption `n\ge 3` & `\text{Per}_r(f)` (L73), local/SDS update (L80, L82), `\text{id}` (L102), Example 1 `F_{2,4}(1,0,1,1)=(0,1,1,0)` (L91), Definition `\ref{Def10}` (L366–369): **all exact verbatim matches**.
- **`isitsolved_watch.py query --no-fail "1511.06966"`:** `1` hit, `IIS-C-5971` (our own shipped `\ref{Conj3}` target `defant-1511.06966-conj3-period-divisibility`, which explicitly excludes `\ref{Conj1}` and `\ref{Conj2}` per `RESULTS.md` L13523).
- **`CHARTER.md` L15 scope:** **Full `\ref{Conj1}` settled unconditionally** — every integer $m \ge 2$ (prime and composite), both $\{F_{m,n}\}_{n \ge 3}$ and $\{G_{m,n}\}_{n \ge 3}$, all $n \ge 3$, and all positive integers $r \ge 1$. `\ref{Conj2}` is explicitly not claimed.

## 2. Independent Line-by-Line Proof Audit (`PROOF.md`)
- **Step 1 (eq. `(1)`):** Sound. For every $n \ge 3$, $i \in \{2, \dots, n-1\}$ is nonempty; $1 \le i-1 < i < i+1 \le n$ gives exact neighbor set $\{v_{i-1}, v_{i+1}\}$ with no wraparound. Under update order $\mathrm{id} = 12\cdots n$, when $F_{v_i}$ acts, $v_{i-1}$ already holds $x^{(t+1)}_{i-1}$ while $v_i, v_{i+1}$ still hold $x^{(t)}_i, x^{(t)}_{i+1}$, and later updates leave coordinate $i$ fixed. Symmetry of $g_{m,c}$ and subtraction in $(\mathbb{Z}/m\mathbb{Z}, +)$ (no primality/invertibility needed) yield eq. `(1)` for all $t \in \mathbb{Z}/r\mathbb{Z}$ (incl. $t=r-1$ via $x^{(r)} = x^{(0)}$, and $r=1$ where $x^{(0)}_i$ cancels to $x^{(0)}_{i+1} = -x^{(0)}_{i-1} - c$). Does not assume bijectivity of $T$.
- **Step 2 (injectivity of $\Phi$):** Sound. Base cases $j=1,2$ fix $x^{(t)}_1, x^{(t)}_2$ for all $t \in \mathbb{Z}/r\mathbb{Z}$; inductive step for $j \in \{3, \dots, n\}$ uses $i=j-1 \in \{2, \dots, n-1\}$ and the IH quantified over all $s \in \mathbb{Z}/r\mathbb{Z}$ (covering both $s=t$ and $s=t+1$) in eq. `(1)`. Evaluating at $t=0$ gives $x=y$.
- **Step 3 (finiteness):** Sound. $\mathrm{Per}_r(T) \subseteq \mathrm{Per}_1(T^r)$ and $|\mathrm{Per}_1(T^r)| \le |(\mathbb{Z}/m\mathbb{Z})^{2r}| = m^{2r}$ imply $\mathcal{R}_r(\{F_{m,n}\}_{n \ge 3}), \mathcal{R}_r(\{G_{m,n}\}_{n \ge 3}) \subseteq \{0, 1, \dots, m^{2r}\}$, finite for every $r \ge 1$.
- **Remarks 1–2:** Both sound (verified computationally below).

## 3. Clean-Room Exact-Arithmetic Verification (prior to reading `verify.py`)
Script: `scratch/clean_check_defant.py` (`.venv/bin/python -B -W error -u`, zero floats).
- Defant Example 1: `F_{2,4}(1,0,1,1) = (0,1,1,0)` confirmed.
- Exhaustive brute-force check over `F_{m,n}` and `G_{m,n}` for `(m, n, rmax)` in `(2, 3..9, 5)`, `(3, 3..6, 4)`, `(4, 3..5, 4)`, `(5, 3..4, 4)`, `(6, 3..4, 3)`: bijectivity, eq. `(1)`, collision-freedom of $\Phi$, and $0 \le |\mathrm{Per}_r(T)| \le |\mathrm{Per}_1(T^r)| \le m^{2r}$ (direct minimal period) all passed (`CLEANROOM_DEFANT_PASS systems=36 checks=154`, exit `0`).
- Remark 2 sharpness confirmed: $|\mathrm{Per}_1(F_{m,4})| = m^2$ (`m=2..6`, plus fixed-point formula for `m=7,8,9,10,12`), and $F_{3,4}^2 = \mathrm{id}$ (checked exhaustively and on all 4 basis vectors), giving $|\mathrm{Per}_1(F_{3,4}^2)| = 81 = 3^4$.
- Remark 1 mixed $c_i \in \{0,1\}$ verified for `(m=2, n=5)`, `(3, 4)`, `(4, 4)`, `(6, 3)`.
- Larger-$n$ end-to-end reconstruction check against `apply_sds` passed for `n in (5,10,15,25)` across `(m,r)` up to `(12,1)` / `(4,2)` / `(2,3)`.

## 4. Author `verify.py` Audit & Execution (after clean-room PASS)
- Executed `.venv/bin/python -B -W error -u targets/defant-1511.06966-conj1-orbit-restricted/verify.py`: exit `0`, `ALL SUITES PASS` (`2608` periodic-orbit instances, sharpness witnesses `m^2` for `m=2..10` and `3^4=81`, non-surjectivity control, `616` symbolic affine cases, mixed vertex-rule check).
- External AST audit: `IMPORTS: [(3, 'import itertools')]`, `AST_BAD: []` (zero `float`, `complex`, `eval`, `exec`, `compile`, `open`, `Decimal`, `Fraction`, `ast.Div`, `ast.Pow`); only `BinOp:Mod` and `BinOp:FloorDiv` (exact division in `mobius` at L142 plus L52 `tmp //= d` guarded by `tmp % d == 0`). Zero tautologies/cheating.

## 5. Tiny Optional Non-Blocking Nits
1. `TARGET.md` L26 states L372–376 is "identical in `v1` and `v4`": the conjecture body `\ref{Conj1}` (L373–375) is verbatim identical, while `v1` (`SDS_Stuff_2_Edit.tex` L472) writes `(1+f_m)` / `SDS-maps` and adds `\beta_{m,n}(r), \epsilon_{m,n}(r)`, `Def10` uses `\gamma_F(r)` and `r\in\mathbb N`, and `v1` omits the post-conjecture remark (L376). Mathematically identical.
2. `verify.py` L227–244 (`check_large_n_linear_algebra`): `build_aff` is checked only on `z0` (not basis vectors), and checking eq. `(1)` on `build_reconstruct_aff` verifies the algebraic inverse of `(1)` itself rather than wraparound consistency against `build_aff` (harmless; `check_exhaustive` tests `2608` orbits end-to-end).
