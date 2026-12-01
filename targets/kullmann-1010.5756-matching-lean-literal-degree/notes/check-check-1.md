# Gate 1 & Gate 2 Independent Verification Receipt — `kullmann-1010.5756-matching-lean-literal-degree`

- **Checker:** `check-1`
- **Target:** `targets/kullmann-1010.5756-matching-lean-literal-degree/` (`TARGET.md`, `PROOF.md`, `verify.py`)
- **Primary Sources:** `tools/.arxiv_cache/eprint/1010.5756/main.tex` (`L1176`) and `tools/.arxiv_cache/eprint/1408.0629/main.tex` (`L2537–2584`, `L3932–3945`, `L4027`, `L4036–4049`, `L4636`)
- **Verdict:** **PASS** (Gate 1 faithful, Gate 2 mathematically sound and computationally verified)

## 1. Gate 1 — Primary-Source Statement & Definition Fidelity
- Checked `TARGET.md` and `PROOF.md` against `1010.5756/main.tex` (`L1176`) and `1408.0629/main.tex` (`L4047–4049` `Question que:exmpmlean1`, `L4636`): verbatim match for both parts ($\mu\mathrm{ld}(F) \ge k+1$ and $\mu\mathrm{ld}(F) \ge K$ for arbitrary $k, K \in \mathbb{N}$ with $F \in \mathcal{M}\text{-}\mathrm{Lean}_{\delta=k}$, $n(F) > 0$, $F \notin \mathrm{Lean}$) and for `Corollary 2`'s unsatisfiable analogue for $k \ge 2$ strengthening `Lemma lem:exmpmlean` (`L4036–4046`).
- Verified exact matching-autarky (`L2553`), surplus (`def:surp`, `L2577–2584`), and full-clause example (`exp:mlcr`, `L3932–3945`) conventions.

## 2. Gate 2 — Line-by-Line Mathematical Audit of `PROOF.md` (`L1–89`)
Checked every step with **0 defects** found:
- **`Theorem 1` (`L24–63`):** For $k, K \ge 1$, $K' = \max(K, k+1) \ge 2$, $n = \max(2K', k+2, 4) \ge 4$, $c = n + k = 2p + r$:
  - $p + r = \lceil(n+k)/2\rceil \le n - 1 < 2^{n-1}$ pairs fit in $A(V)$, yielding $c$ distinct full clauses, $n(F_{k,K}) = n > 0$, $\delta(F_{k,K}) = k$.
  - Every nonempty $U \subseteq V$ touches all $c$ full clauses, so $\mathrm{surp}(F_{k,K}) = k \ge 1$ ($F_{k,K} \in \mathcal{M}\text{-}\mathrm{Lean}_{\delta=k}$, also verified directly by $|U| \le n < n + k$).
  - Since $c \le 2n - 2 < 2^n$, some $D \in A(V) \setminus F_{k,K}$ yields a satisfying assignment $\varphi_D$, so $F_{k,K} \in \mathrm{Sat} \setminus \{\top\}$ and $F_{k,K} \notin \mathrm{Lean}$.
  - Each complementary pair $\{C_j, \overline{C}_j\}$ contributes $+1$ to every literal $x \in \mathrm{lit}(V)$, giving $\mu\mathrm{ld}(F_{k,K}) \ge p = \lfloor (n+k)/2 \rfloor \ge K' = \max(K, k+1)$.
- **`Corollary 2` (`L71–82`):** For $k \ge 2$, $K' = \max(K, k+1) \ge 3$, $n = \max(2K', k+4, 6) \ge 6$, $c' = n + k - 2$: $F^{\mathrm{UNSAT}}_{k,K} = \{\{1\}, \{-1\}\} \cup F_{\mathrm{full}}$ has $n+k$ distinct clauses, $\delta = k$, trivial unsatisfiability, $\mathrm{surp} = k - 1 \ge 1$ (splitting at $1 \in U$ vs $1 \notin U$), and $\mu\mathrm{ld} \ge p' = \lfloor (n+k-2)/2 \rfloor \ge K'$.

## 3. Gate 2 — Computational & AST Audit Results
- **Independent zero-float verifier (`notes/indep_check_check-1.py`, written before reading `verify.py`):**
  - Command: `.venv/bin/python -u targets/kullmann-1010.5756-matching-lean-literal-degree/notes/indep_check_check-1.py` -> exit `0`
  - `[indep] Suite 1 PASS: Exhaustive matching-autarky checks (1536 assignments across n=4,6)` (Kuhn bipartite matching on $F_{1,2}$, $F_{2,2}$, $F^{\mathrm{UNSAT}}_{2,2}$ across all $3^n - 1$ partial assignments)
  - `[indep] Suite 2 PASS: 100 SAT F_{k,K} + 90 UNSAT F^UNSAT_{k,K} instances verified.`
  - `[indep] ALL CHECKS PASSED`
- **Target `verify.py` (Suites 0–3):**
  - Command: `.venv/bin/python -u targets/kullmann-1010.5756-matching-lean-literal-degree/verify.py` -> exit `0`, final `PASS`
  - `Suite 0 PASS: AST pure-integer check (floats=[], truedivs=[], float_calls=[], rands=[])`
  - `Suite 1 PASS: Verified 80 F_{k,K} (k=1..10, K=1..8) and 72 F^UNSAT_{k,K} (k=2..10, K=1..8)`
  - `Suite 2 PASS: Exact 2^n-1 subset surplus verified across 11 SAT + 5 UNSAT instances; exhaustively checked 44616 nontrivial partial assignments (0 matching autarkies)`
  - `Suite 3 PASS: Verified M(V) singular-variable limitation (minldeg=1) vs F_{1,K} (minldeg>=max(K,2))`
- **External AST Audit (both scripts):**
  - `targets/kullmann-1010.5756-matching-lean-literal-degree/verify.py`: `lines=335 floats=[] divs=[] float_calls=[] random=[]`
  - `targets/kullmann-1010.5756-matching-lean-literal-degree/notes/indep_check_check-1.py`: `lines=207 floats=[] divs=[] float_calls=[] random=[]`
