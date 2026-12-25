# Blind Adversarial Audit: `liu-csl2015.423-realizable-ccp-peak`

- **Auditor:** `audit-5` (strictly blind Pro audit; read only `TARGET.md`, `COUNTEREXAMPLE.md`, `verify.py`, and the downloaded primary-source VoR PDF)
- **Date:** `2026-12-25`
- **Verdict:** **`PASS`**

---

## Executive Summary

**Verdict: `PASS` (0 blocking defects; 1 minor non-blocking parenthetical nit).** The 4-rule terminating, rank non-increasing, layered TRS
$$R = \{\, f(x, x, x) \to a,\quad f(y, c(y), c(c(c(y)))) \to b,\quad k \to e,\quad k \to c(e) \,\}$$
rigorously refutes the open problem of Liu, Jouannaud, and Ogawa (*CSL 2015*, *LIPIcs* **41**:423–440, §6.3, p. 437): its cyclic critical pair $\langle a, b \rangle$ is realizable (across every Figure 1 solved form in both orientations) and non-joinable, yet **no finite term $u$ satisfies $a \leftarrow\!\!\leftarrow_R u \rightarrow\!\!\rightarrow_R b$** (so $\langle a, b \rangle$ yields no finite $\to_R$-local peak, no finite sub-rewriting local peak $\to_{RR}$, and no finite peak at all). Both scope remarks (infinite rational trees vs. finite local peaks, and lower-layer Church-Rosserness on $T_1$) are stated with complete precision and honesty.

---

## 1. Primary-Source Verification

Downloaded and inspected the published Version of Record directly from Dagstuhl LIPIcs (`/tmp/liu_csl2015.pdf`, `https://drops.dagstuhl.de/storage/00lipics/lipics-vol041-csl2015/LIPIcs.CSL.2015.423/LIPIcs.CSL.2015.423.pdf`, 18 pp., *CSL 2015*, *LIPIcs* **41**:423–440, `doi:10.4230/LIPIcs.CSL.2015.423`, CC-BY), including high-resolution page images of pp. 431–433 and 437 to verify all linearization overlines $\overline{l}$:

1. **Exact Open Problem (§6.3, p. 437):**
   > *"Theorem 35 can also be used negatively by exhibiting some realizable cyclic critical pair which is not joinable: this is the case of example NKH. In general, if some realizable cyclic critical pair leading to a local peak is not joinable, then the system is non-confluent. Whether a realizable cyclic critical pair always yields a local peak is still an open problem which we had no time to investigate yet."*
   Matches `TARGET.md` and `COUNTEREXAMPLE.md` verbatim.
2. **Exact Definitions Verified Against High-Res VoR Images:**
   - Figure 1 unification rules (`Remove`, `Decomp`, `Conflict`, `Choose`, `Coalesce`, `Swap`, `Merge`, `Replace`, `Merep`, p. 427), Definition 8 (solved form, p. 427), Definitions 12/14/16 (cyclic rewrite system, cyclic unifier, canonical cyclic unifier, pp. 429–430).
   - Definition 19 (`(DLO)`, `SOF`, `OF` with overlines $\overline{l}, \overline{g}, \overline{v}$, p. 431).
   - Definitions 21–22 (rank $\mathrm{rk}(t)$ via linearized redexes $\overline{l}\sigma$, and rank non-increasingness, p. 431).
   - Definition 32 (cyclic critical pair & realizability, p. 433) and Definition 34 / Theorem 35 (pp. 434–437). Notice the open question on p. 437 carries **no** lower-layer Church-Rosser assumption.

---

## 2. Line-by-Line Proof Audit

1. **Layeredness (Definition 19, `(DLO)`):** Verified airtight. Every strict non-variable subterm of every rule LHS is $c$-rooted ($c(y), c^2(y), c^3(y)$), and no rule LHS has root $c$, so $\mathrm{OF}$ holds on every strict non-variable subterm of every rule LHS, $\mathrm{SOF}(l_i)$ holds for all four rules, and linearized overlaps occur only at $p = \Lambda$.
2. **Rank non-increasing (Definitions 21–22) & Termination:** Verified airtight. Structural induction establishes $\mathrm{rk}(a) = \mathrm{rk}(b) = \mathrm{rk}(e) = \mathrm{rk}(z) = 0$, $\mathrm{rk}(k) = 1$, $\mathrm{rk}(c(s)) = \mathrm{rk}(s)$, and $\mathrm{rk}(f(t_1, t_2, t_3)) = 1 + \max(\mathrm{rk}(t_1), \mathrm{rk}(t_2), \mathrm{rk}(t_3))$ (with both linearized rules $\overline{l_1}, \overline{l_2}$ giving the identical value when both match). Every rule strictly decreases rank at the redex position and strictly decreases $\#f + \#k$, so $R$ is terminating and rank non-increasing.
3. **Cyclic critical pair & canonical cyclic unifier (Figure 1, Defs. 8/12/14/16/32):** Verified every single Figure 1 step from $f(x, x, x) = f(y, c(y), c^3(y))$ to solved form $S = (x = c(y) \land y = c(y))$ with $\eta_S = \emptyset$ and $R_S = \{x \to c(y), y \to c(y)\}$ (satisfying Def. 8 and Def. 14(i), (ii), (iii)(b) with $9$-step and $5$-step convergence to $f(c^3(y), c^3(y), c^3(y))$). Independently confirmed that across **both** orientations of the equation ($l_1 = l_2$ and $l_2 = l_1$), the only Figure 1 normal forms are $S$, $S' = (x = c^3(y) \land y = c(y))$, and symmetric $S'' = (x = c(x) \land y = c(x))$, and all three are realizable ($\theta = \{x \mapsto k, y \mapsto k\}$ realizes $S$ and $S''$; $\theta_{\mathrm{both}} = \{x \mapsto c^2(k), y \mapsto k\}$ realizes $S$ and $S'$).
4. **No finite peak $a \leftarrow\!\!\leftarrow_R u \rightarrow\!\!\rightarrow_R b$:** Verified completely airtight.
   - `lead_c` drift bound: writing $w = c^m(v)$ with $\mathrm{root}(v) \neq c$, no rule has root $c$, so all rewrites stay inside $v$; for $v = k$, reducts are $\{k, e, c(e)\}$ giving $\mathrm{lead\_c} \in \{m, m+1\}$; for $v \in \{a, b, e\} \cup X$ or $f$-rooted $v$, every reduct has root $\neq c$, giving $\mathrm{lead\_c} = m$. Thus $|\mathrm{lead\_c}(w_1) - \mathrm{lead\_c}(w_2)| \le 1$ for all $w_1 \leftarrow\!\!\leftarrow_R w \rightarrow\!\!\rightarrow_R w_2$.
   - Any finite $u$ with $a \leftarrow\!\!\leftarrow_R u \rightarrow\!\!\rightarrow_R b$ must be $f(u_1, u_2, u_3)$ reducing internally to $f(t, t, t) \to a$ and $f(s, c(s), c^3(s)) \to b$; the drift bound on $u_1$ gives $\mathrm{lead\_c}(t) \le \mathrm{lead\_c}(s) + 1$, while on $u_3$ it gives $\mathrm{lead\_c}(t) \ge \mathrm{lead\_c}(s) + 2$, contradiction.
5. **Scope Remarks:** Completely accurate and transparent (including Scope Remark 2 on lower-layer Church-Rosserness on $T_1$).

### Minor Non-Blocking Nit
- **`COUNTEREXAMPLE.md` line 51:** Notes parenthetically that Lemma 23's syntactic shortcut uses non-linear $l'$ in $l[x]_p \ge_\bullet l'$. Inspecting the high-res VoR image of p. 432 shows that Lemma 23(ii) actually does have an overline $\overline{l}[x]_p \ge_\bullet \overline{l'}$ (invisible in plain text extraction). Completely non-blocking because `COUNTEREXAMPLE.md` proves Definition 22 directly from Definition 21 without invoking Lemma 23 (and $R$ satisfies Lemma 23 as well).

---

## 3. Computational Verification

### 3.1 Author's Verifier (`verify.py`)
```text
$ .venv/bin/python -B -W error -u targets/liu-csl2015.423-realizable-ccp-peak/verify.py
T1_RULES_VALID: OK (4 rules)
T2_LAYERED_DLO: OK
T3_FIG1_ALL_NFS: OK (count=2, [((('var', 'x'), ('fun', 'c', (('fun', 'c', (('fun', 'c', (('var', 'y'),)),)),))), (('var', 'y'), ('fun', 'c', (('var', 'y'),)))), ((('var', 'x'), ('fun', 'c', (('var', 'y'),))), (('var', 'y'), ('fun', 'c', (('var', 'y'),))))])
T4_DEF14_III_B_CONVERGENCE: OK
T5_REALIZABLE_AND_NONJOINABLE: OK
T6_EXHAUSTIVE_CHECKS: OK (rk_steps=2940, drift_terms=40, peak_terms=1468)
T7_RK_CLOSED_FORM: OK
T8_TERMINATION_MEASURE: OK
AST_AUDIT: {'fl_literals': [], 'fl_ids': [], 'divs': [], 'fdivs': 0}
ALL_CHECKS_PASSED
```
- Exit code `0`, AST-pure (`539` lines, zero floats/divisions).

### 3.2 Independent Zero-Shared-Code Verifier (`/tmp/audit_liu.py`)
```text
$ .venv/bin/python -B -W error -u /tmp/audit_liu.py
INDEPENDENT_LIU_AUDIT_DONE terms=2065 rk_steps=3400 scope_remark2_peak=True elapsed=0.35s
```
- Exit code `0`. Independently verified:
  - Exhaustive Figure 1 normal forms for **both** orientations ($l_1 = l_2$ yields 2 NFs; $l_2 = l_1$ yields 3 NFs including symmetric $\{x \to c(x), y \to c(x)\}$), and realizability of all three.
  - Exhaustive check of all finite terms up to size `6` plus `160` deeper nested `f`-terms (`2,065` terms, `3,400` 1-step rank checks): rank non-increasing everywhere, `lead_c` drift $\le 1$ everywhere, and zero finite peaks $a \leftarrow\!\!\leftarrow_R u \rightarrow\!\!\rightarrow_R b$.
  - Scope Remark 2 sanity check (`k -> c(k)` makes `f(k, c(k), c^3(k))` a valid finite peak).

---

## 4. Final Verdict

**`PASS`** — Ready for Gate 3 prior-art / citation sweep by `@watch-1`.
