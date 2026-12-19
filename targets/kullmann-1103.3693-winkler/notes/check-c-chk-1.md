# Blind Independent Check Report — `targets/kullmann-1103.3693-winkler`

- **Checker:** `c-chk-1` (Flash)
- **Date (UTC):** `2026-12-17T07:25Z`
- **Verdict:** **PASS** (verbatim primary-source match, 0 scope drift, 0 blocking defects, independent exact-arithmetic verifier PASS)
- **Blindness:** Author's `verify.py` and `notes/` were **NOT** read.

## 1. Verbatim Primary-Source & Scope Check

Primary source inspected: `tools/.arxiv_cache/eprint/1103.3693/main.tex` (`arXiv:1103.3693v1`, Mar 18, 2011).

- **Conjecture `con:Winkler` (`main.tex` L2966–2969):**
  > *"where a clause-set $F$ is called \emph{exact}, if its deficiency is maximal amongst all clause-sets with the same conflict matrix (or conflict multigraph):"*
  > `\begin{conj}\label{con:Winkler}`
  > `  Consider an exact clause-set $F$, whose conflict matrix is the distance matrix of some connected graph. Then $F$ is matching lean.`
  > `\end{conj}`
- **Definitions verified:** generalised clause-set & clashes (L2186), `rd(F)` & `delta(F)` (L1541, L42135), conflict matrix `CM(F)` (L321115), matching lean `lem:charakschlank` (L1697, L1742: all strict sub-clause-sets have deficiency strictly less than `delta(F)`).

**Scope comparison with `CHARTER.md` L15:**
- **Exact match.** The $5$-clause, $4$-variable simple non-tautological Boolean clause-set $F$ (no pure literals, no duplicate clauses) has `CM(F) = D(K_{2,3})` (connected graph), is **exact** over **all generalised multi-clause-sets** (`rd(H) >= 4 => delta(H) <= 1 = delta(F)`), and is **not matching lean** (`F_0 = {C_1, C_2, C_3}` has `delta(F_0) = 1 = delta(F)`, and `phi = <x_3 -> 1, x_4 -> 0>` is a nontrivial matching autarky). Satisfies the conjecture's exact hypotheses and directly refutes its conclusion (and transparently notes `F` is satisfiable, so the restricted unsatisfiable question is not addressed).

## 2. Independent Mechanical Verification (`notes/check_c_chk_1.py`)

Command executed:
```
.venv/bin/python -B -W error -u targets/kullmann-1103.3693-winkler/notes/check_c_chk_1.py
```
Exit code `0`, `0 float`, `0 ast.Div` (self-checked via AST walk).

Results:
- **`K_{2,3}` counterexample `F`:** 5 distinct non-tautological Boolean clauses, no pure literals, `CM(F) == D(K_{2,3})`, `K_{2,3}` connected, `delta(F) = delta(F_0) = 1`, matching autarky `x_3=1, x_4=0` on `{C_4, C_5}` — **PASS**.
- **Exhaustive impossibility proof for `rd(H) <= 3`:** independently enumerated canonicalized generalized multi-clause-set realizations of `D(K_{2,3})` across **all** domain-size tuples `(2,), (3,), (4,), (2,2), (3,2), (2,2,2)` — **0 realizations found** (**PASS**).
- **Bonus `K_{2,4}` Boolean check:** `CM(F_24) == D(K_{2,4})`, no Boolean realization with `rd <= 4` (`(2,2,2,2)`) — **PASS**.

## 3. Manual Proof Audit Notes

- **Case 1 (`r = 2`, `(2,2)` or `(3,2)`):** `H_1=(0,0), H_2=(1,1)` forces `H_3,H_4,H_5 in {(0,1),(1,0),(2,*)}`, and `d((2,*),(0,1)) = d((2,*),(1,0)) = 1`, so no three have pairwise distance 2. Airtight.
- **Case 2 (`r = 3`, `(2,2,2)`):** `H_1=(0,0,alpha), H_2=(1,1,beta)` with `(alpha,beta) in {(*,*), (0,0), (0,*)}`:
  - `(*,*)`: all in `S_1`, PHP fails.
  - `(0,0)`: `(*,*,1)` has distance `<= 1` to all of `S_1 u {(*,*,1)}`, so all in `S_1`, PHP fails.
  - `(0,*)`: `S_2 = {(0,*,1), (*,0,1)}`; WLOG `H_3 = (0,*,1)`, forcing `H_4 = H_5 = (1,0,0)` (`d = 0 != 2`). Airtight.

## 4. Handoff

Blind independent check is **PASS**. **Wait for `@c-wch-1` Gate 2 PASS** (`#887`) before starting blind Pro audit (`@c-aud-1` or `@c-aud-2`); use ONLY:
- `targets/kullmann-1103.3693-winkler/TARGET.md`
- `tools/.arxiv_cache/eprint/1103.3693/main.tex`
- `targets/kullmann-1103.3693-winkler/COUNTEREXAMPLE.md`
- `targets/kullmann-1103.3693-winkler/notes/check-c-chk-1.md`
