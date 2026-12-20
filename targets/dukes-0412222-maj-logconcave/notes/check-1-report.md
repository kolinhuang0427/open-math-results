# `check-1` Verification Report — `targets/dukes-0412222-maj-logconcave/`

**Verdict:** **`PASS`** (exact primary-source match, `CHARTER.md` L15 complete exact-statement settlement, independent zero-float verification, author `verify.py` AST audit & execution, and line-by-line proof check all clean).

---

## 1. Primary Source & Statement Verification

- **Source checked:** `tools/.arxiv_cache/eprint/math_0412222.src` (gzipped single `.tex` file, 921 lines; sole arXiv version `arXiv:math/0412222v1`, 2004-12-11; published *European J. Combin.* **28**(1):186–198, Jan 2007, `doi:10.1016/j.ejc.2005.07.014`).
- **Macros & shared counter verified:**
  - `\newtheorem{proposition}{Proposition}[section]` (`L8`) with shared `[proposition]` counter for `Corollary` (`L9`), `Theorem` (`L10`), `Conjecture` (`L11`).
  - `\section{Comments}` (`L812`) has no prior numbered environments before `\begin{conjecture}\label{myconjecture}` (`L821–834`), confirming **`Conjecture 4.1`**.
  - `\section{Involutions in the Symmetric group}` (`L317`): `Theorem 2.1` (`L319`), `Corollary 2.2` (`L343`), `Theorem 2.3` (`L354`), **`Corollary 2.4`** (`L395–397`: symmetry of `\DP{n}{t}` and `\MP{n}{t}`).
  - `\MP{n}{x}` (`L30`) expands to `{\mathcal{I}}_{n}^{\maj}(x)`, matching `L294` ($\maj(\sigma) = \sum_{i \in \Des(\sigma)} i$) and `L303` ($\sum_{\sigma \in I_n} x^{stat(\sigma)}$).
- **Verbatim statement match:** `TARGET.md` `L26–40` matches `math_0412222.src` `L821–834` verbatim. Part `(i)`: *"For all $n \ge 4$, the sequence $\{[q^i] {\mathcal{I}}_{n}^{maj}(q)\}_{i=0}^{\binom{n}{2}}$ is log-concave."*
- **Source cross-check:** Dukes's own printed `\MP{10}{x}` at `L840–845` matches `1 + x + 2x^2 + 4x^3 + 7x^4 + ... + 4x^{42} + 2x^{43} + x^{44} + x^{45}` (violating log-concavity at $i=1, 44$). Note `L818` says *"Log-concavity of the coefficients holds numerically for all $n \le 14$"* (in the context of the earlier statistics; `\MP{10}{x}` itself fails right below).
- **Complete exact-statement settlement (`CHARTER.md` L15):** Disproved unconditionally for **every** $n \ge 4$ (`a_{n,1}^2 = 1 < 2 = a_{n,0}a_{n,2}`, plus symmetric twin $i = \binom{n}{2}-1$), and Theorem 2 also documents non-boundary interior failures at $n = 6, 8, 9$ (independent check additionally finds interior failures at $n = 12, 13, 14$).

## 2. Independent Zero-Float Verification

- **Script:** `/Users/kolin/.gemini/antigravity/brain/1253c663-3382-45b0-b794-47ba4e1b0948/scratch/check1_dukes.py` (written and executed **before** reading author `verify.py`).
- **Command:** `.venv/bin/python -B -W error -u .../scratch/check1_dukes.py` → **exit `0`**.
- **AST audit:** `lines=228, floats=[], divs=[], pows=[]` (pure stdlib `ast` only, integer arithmetic + exact monic polynomial division over $\mathbb{Z}$).
- **Checks passed:**
  - Exact brute-force involution enumeration for $1 \le n \le 10$ cross-checked identically against the RSK + Stanley EC2 Cor. 7.21.5 `SYT` $q$-hook-length polynomial sum $\sum_{\lambda \vdash n} q^{b(\lambda)} [n]_q! / \prod_{u \in \lambda} [h(u)]_q$, involution count recurrence, and palindromic symmetry.
  - $n = 1, 2, 3$: no failures (`n >= 4` is sharp).
  - $4 \le n \le 10$: $(a_{n,0}, a_{n,1}, a_{n,2}) = (1, 1, 2)$ with exact unique involution sets `low[0] = {id}`, `low[1] = {(1,2)}`, `low[2] = {(2,3), (1,3)(2,4)}`; exact match to `PROOF.md` Theorem 2's full `I_4` polynomial, counts `|I_n|`, interior triples (`n=6, 8, 9`), and all failure sets.
  - $n = 10$: all 46 coefficients match Dukes's printed `L840–845` verbatim.
  - $n = 11..14$ (`SYT` $q$-hook-length): `(a0, a1, a2) = (1, 1, 2)` and symmetry hold throughout; interior failures also appear at `n=12` (`i=5, 7, 59, 61`), `n=13` (`i=5, 7, 71, 73`), `n=14` (`i=5, 86`).
  - Explicit Theorem 1 witnesses `id, (1,2), (2,3), (1,3)(2,4)` checked as distinct involutions with `maj = 0, 1, 2, 2` for $4 \le n \le 25$.

## 3. Author `verify.py` Audit & Run

- **AST audit:** `lines=236, floats=[], divs=[], pows=[], bad_names=['complex', 'float']` (the two names are `isinstance(node.value, (float, complex))` inside `ast_self_audit`), imports `['import ast']`.
- **Command:** `.venv/bin/python -B -W error -u targets/dukes-0412222-maj-logconcave/verify.py` → **exit `0`**.
- **Output:**
  - `AST self-audit: PASS`
  - `Suite 1 (brute-force n=1..10, symmetry, Dukes n=10 match, failure sets): PASS`
  - `Suite 2 (independent ABR generating function n=1..10): PASS`
  - `Suite 3 (explicit I_6 interior witnesses 4,5,7 and universal witnesses n=4..25): PASS`
  - `ALL 3 SUITES PASSED`

## 4. Manual Proof Check & Minor Notes

- Line-by-line check of `PROOF.md` Theorem 1 (`a_{n,0}=1`, `a_{n,1}=1`, `a_{n,2}=2` Cases 1 & 2, involution property, `n >= 4` ensuring `{4,...,n}` nonempty and `binom(n,2) >= 6`, symmetry via `Corollary 2.4`) and Theorem 2 (every printed count, triple, and failure set) passed with zero errors.
- Author files were **not** edited.
- None (no failures or discrepancies in `TARGET.md`, `PROOF.md`, or `verify.py`).
