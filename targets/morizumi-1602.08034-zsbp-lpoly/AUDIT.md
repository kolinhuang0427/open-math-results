# Blind Audit Report: `morizumi-1602.08034-zsbp-lpoly`

- **Auditor:** `audit-b-1` (strictly blind Pro audit)
- **Target files audited:** `TARGET.md`, `PROOF.md` (primary source `arXiv:1602.08034v1` extracted independently; no author notes or attempt logs read)
- **Verdict: PASS**

---

## 1. Primary-Source Verification

Verified verbatim against `arXiv:1602.08034v1` (`corr1602.tex`, Hiroki Morizumi, *"Zero-Suppressed Computation: A New Computation Inspired by ZDDs"*, Feb 2016 / *IWOCA 2018*, LNCS 10979:263–272, `DOI:10.1007/978-3-319-94667-2_22`):

1. **Exact Model (`corr1602.tex` L70–76, L141–168, L273–281):**
   - Deterministic (unordered, read-many, arbitrary-width, finite DAG) **zero-suppressed branching program** (`ZSBP`, same definition as unordered `ZDD`): internal nodes labeled by variables with $0$-edge and $1$-edge (parallel edges permitted, as in `lem:conv1` L298–299); sink nodes labeled $0$ or $1$; size = total node count; outputs $1$ iff the unique computation path $P_Z(x)$ reaches a $1$-sink **and** every variable not appearing on $P_Z(x)$ is assigned $0$.
   - Layered width (`L166–168`): nodes arranged in levels with edges strictly between consecutive levels; width = largest level size.
2. **Exact Open Question (`corr1602.tex` §1 L110–112, §3.2 L373–376, §4 L558–560):**
   - *"Is the class of decision problems solvable by a nonuniform family of polynomial-size zero-suppressed branching programs equal to $\mathsf{L/poly}$?"*
   - Confirmed Morizumi's §3.3 reasoning (`L414–423`) that tracking passed variables in a single pass requires $n$ bits and cannot fit in logarithmic space, motivating the open question between $\mathsf{L/poly}$ and nonuniform $\mathsf{NC}^2$.
3. **Exact Settlement & Scope Honesty:**
   - Theorem 1 & Corollary 1 answer the question unconditionally in the **affirmative**: nonuniform `poly-ZSBP` $= \mathsf{L/poly}$ and logspace-uniform `poly-ZSBP` $= \mathsf{L}$, via an elementary $(n + 1)$-pass sequential simulation of exact size $n s_I + n + 2 \le (n + 1)s + 1$ ($\le (n + 1)s$ for $s \ge 2$).
   - Corollary 2 gives a layered width-$(w + 2)$ simulation of exact size $n s_I + 2nd + 2n + 2 \le n(s + 2d + 1) + 2$.
   - `TARGET.md` L28–33 and `PROOF.md` L32 honestly exclude zero-suppressed Boolean circuits (§4 para 1), optimizing the $O(n)$ blow-up or exact width $w$, and nondeterministic/randomized/quantum variants.

---

## 2. Line-by-Line Mathematical Audit

| Section / Lines | Claim | Audit Status & Verification |
|---|---|---|
| §2 Theorem 1 (`L36–90`) | Direct BP simulation $B$ of any `ZSBP` $Z$: DAG acyclicity, exact node count $n s_I + n + 2 \le (n+1)s + 1$ ($\le (n+1)s$ for $s \ge 2$), exact functional equivalence | **PASS.** Verified topological ordering (`Copy 0 < g_1 < Copy 1 < ... < g_n < Copy n < bot_1, bot_0`): every transition moves strictly forward. Checked exact count $s_I + \sum_{i=1}^n (s_I - |\lambda^{-1}(x_i)|) + n + 2 = n s_I + n + 2$, and verified both upper bounds for all $n \ge 1, s \ge 1$ (incl. $s = 1 \implies s_I = 0$, $|V_B| = n + 2 \le (n+1)s + 1$, and $s \ge 2 \implies s_I \le s - 1 \implies ns + 2 \le (n+1)s$ even with a single sink!). Verified Claims $0, 1, \dots, n$ across all edge cases: $v_{\mathrm{start}} \in V_S$, $\lambda(v_{\mathrm{start}}) = x_i$, repeated queries of $x_i$ along $P_Z(x)$, and parallel edges. |
| §3 Corollary 1 (`L95–98`) | Nonuniform `poly-ZSBP = L/poly` and logspace-uniform `poly-ZSBP = L` | **PASS.** Combines Morizumi's Lemma `lem:conv1` (`s -> s + n`, manifestly logspace-uniform) with Theorem 1 + Cobham (1966) for nonuniform, and direct $O(\log n + \log s)$-space sequential execution storing $(i, u) \in \{0, \dots, n\} \times V(Z_n)$ for uniform. |
| §3 Corollary 2 (`L100–107`) | Layered `ZSBP` (width $w$, depth $d \ge 1$, sinks at level $d$) $\to$ layered deterministic BP of width $\le w + 2$, exact size $n s_I + 2nd + 2n + 2 \le n(s + 2d + 1) + 2$ | **PASS.** Checked all level indices: $L_i = i(d+1) - 1$, $L_1 = d$, $L_{n+1} = D = (n+1)d + n$; verified every edge goes strictly from level $t$ to $t + 1$ (`Copy 0`, reject rail $q_d \dots q_D$, bypass rails $p^{(i)}_1 \dots p^{(i)}_{d+1}$, gates $g_i$, and $\phi'_i$); verified max level width $\le w + 2$ and exact node count $n s_I + (D - d) + nd + n + 2 = n s_I + 2nd + 2n + 2 \le n(s + 2d + 1) + 2$. |

---

## 3. Independent Exact Zero-Float Verification (Pre-`verify.py`)

Before inspecting `verify.py`, we wrote and executed `scratch/independent_check_morizumi1602.py` under `.venv/bin/python -B -W error -u` (AST-verified zero float literals and zero `ast.Div`, pure `int`):

- **Exit code:** `0` (`ALL INDEPENDENT ZERO-FLOAT CHECKS PASSED.`).
- **Corner cases:** Verified exact truth-table equality over all $2^n$ inputs for $s = 1$ constant $0$ and $\bigwedge \neg x_i$ ($n = 1, 4$), $s = 2$ single-sink start=$x_1$ with parallel edges, and Morizumi's $E^4_1$.
- **500 random unordered read-many multi-sink `ZSBP`s ($n = 1..6$, up to 18 nodes):** Verified DAG acyclicity via Kahn's algorithm, exact node count $n s_I + n + 2$, and exact equality across all $2^n$ inputs between raw `ZSBP`, Theorem 1 `BP` $B$, and the Corollary 1 logspace simulator (`0` mismatches).
- **200 random layered `ZSBP`s + tight `n=10, s=2, d=1` witness (`size = 52 == 52`, all $1{,}024$ inputs):** Verified strict consecutive levels, width $\le w + 2$, exact size $n s_I + 2nd + 2n + 2$, and exact equality on all $2^n$ inputs (`0` mismatches).

---

## 4. Mechanical `verify.py` Run

After completing the blind audit and independent check, we inspected and ran:
```
.venv/bin/python -B -W error -u targets/morizumi-1602.08034-zsbp-lpoly/verify.py
```
- **Result:** Exit code `0`, `ALL CHECKS PASSED` (AST-verified zero floats and zero `ast.Div`; checks 9 corner cases, 2,000 random unordered read-many multi-sink `ZSBP`s, 500 random layered `ZSBP`s, and the tight `n=10, s=2, d=1` witness). *(Harmless cosmetic stale docstring comment in `verify.py` L7 quoting `(n+1)*(s + 2d) + 2`, whereas `verify.py` L280, `PROOF.md`, and `TARGET.md` all assert the exact bound `n*(s + 2d + 1) + 2`.)*

---

## 5. Verdict

**Verdict: PASS.** Completely self-contained, elementary, and airtight (zero flaws and zero typos in `PROOF.md`), unconditionally resolving Hiroki Morizumi's 10.8-year-old main open question (`arXiv:1602.08034v1` / *IWOCA 2018*, §1 & §3.2 & §4) in the affirmative: nonuniform `poly-ZSBP` $= \mathsf{L/poly}$ and uniform `poly-ZSBP` $= \mathsf{L}$.
