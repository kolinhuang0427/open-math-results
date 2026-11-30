# Gate 1 & Gate 2 Soundness / Bug-Hunt Receipt (`check-1`)

- **Target:** [`targets/johnson-1403.6347-k-coloring-shortest-path/`](file:///Users/kolinhuang/Documents/open-math/targets/johnson-1403.6347-k-coloring-shortest-path/)
- **Primary sources:**
  - [`tools/.arxiv_cache/eprint/1403.6347/main.tex`](file:///Users/kolinhuang/Documents/open-math/tools/.arxiv_cache/eprint/1403.6347/main.tex) (Johnson, Kratsch, Kratsch, Patel, Paulusma, `arXiv:1403.6347v4`, §1 `L54–56, L81–91`, §5 `L910–914`)
  - [`tools/.arxiv_cache/eprint/1404.0337.src`](file:///Users/kolinhuang/Documents/open-math/tools/.arxiv_cache/eprint/1404.0337.src) (`FPTrecol12_clean.tex`, Bonsma–Mouawad, `arXiv:1404.0337`, `Algorithm 1–2`, `Lemmas lem:listRecol, lem:invariant, lem:main_alg_correct_easy, lem:main_alg_correct_hard, lem:main_alg_runtime`)
- **Inspected files:** [`TARGET.md`](file:///Users/kolinhuang/Documents/open-math/targets/johnson-1403.6347-k-coloring-shortest-path/TARGET.md), [`PROOF.md`](file:///Users/kolinhuang/Documents/open-math/targets/johnson-1403.6347-k-coloring-shortest-path/PROOF.md), [`notes/scout-10-screen.md`](file:///Users/kolinhuang/Documents/open-math/targets/johnson-1403.6347-k-coloring-shortest-path/notes/scout-10-screen.md), [`notes/lit-check.md`](file:///Users/kolinhuang/Documents/open-math/targets/johnson-1403.6347-k-coloring-shortest-path/notes/lit-check.md), [`verify.py`](file:///Users/kolinhuang/Documents/open-math/targets/johnson-1403.6347-k-coloring-shortest-path/verify.py), [`notes/indep_check_check-1.py`](file:///Users/kolinhuang/Documents/open-math/targets/johnson-1403.6347-k-coloring-shortest-path/notes/indep_check_check-1.py)
- **Verdict:** **PASS** (Gate 1 statement fidelity + Gate 2 algorithmic soundness, `PROOF.md` `Lemmas 1–5`, and zero-float `verify.py`)

---

## 1. Gate 1 — Statement Fidelity Against `1403.6347` & `1404.0337`

- **`TARGET.md` & `PROOF.md` vs `1403.6347v4` `main.tex`:**
  - Quotes Section 5 Conclusions `L910–914` verbatim asking for a single-exponential FPT algorithm for `$k$-Colouring Reconfiguration` parameterized by $\ell$.
  - Formal definition matches `main.tex` §1 `L54–56`, `L81–91` (proper $k$-colourings $\alpha, \beta$, positive integer $\ell$, path of length $\le \ell$ changing 1 vertex per step).
- **`PROOF.md` & `lit-check.md` vs `1404.0337` (`FPTrecol12_clean.tex`):**
  - Confirmed `Algorithm 1 (ListRecolor)` (`L730–764`) runs unmemoized depth-$\ell$ branching in $O(p^\ell \operatorname{poly}(n))$ (`p = \sum (|L(v)|-1) <= \ell`).
  - Confirmed `Algorithm 2 (Recolor)` (`L770–806`) has a boundary bug at `L796` (`2 \le |U| \le \ell`) failing at $\ell = 1$, cleanly fixed in `PROOF.md` Step 4 (`L49`: $2 \le |U| \le \ell - \text{cost} - |A_{\mathrm{rem}}| + 1 \le \ell + 1$).

---

## 2. Gate 2 — Audit of `PROOF.md` (`Lemmas 1–5`) & Soundness/Runtime Bug-Hunt

Audited `PROOF.md` (`L1–170`) line-by-line:
1. **`Lemma 1` (Invariant & Soundness, `L65–79`):** Disjointness $A \cap B = \emptyset$, exact characterization of $A$ on $V \setminus B$, and crossing-edge condition $\alpha(w) \notin L(u)$ ($u \in B, w \in V \setminus B$) hold by induction; any `BFSListRecolor` witness extends by $\alpha|_{V \setminus B}$ to a valid $\le \ell$-step recolouring in $G$, including when $L(v)$ is non-minimal.
2. **`Lemma 2` (Completeness Under Multi-Recolourings & Detour Colours, `L83–102`):** Exact used-colour sets $U_R(v) := \{\gamma_i(v)\}$ include vertices toggling back to $\alpha(v)=\beta(v)$ and intermediate detour colours outside $\{\alpha(v),\beta(v)\}$. Since $A \subseteq B^* \setminus B$ and $|U_R(u)| - 1 \ge 1$ for $u \in B^* \setminus B$, $\text{cost} + |A| \le \sum_{B^*} (|U_R(u)|-1) \le \ell$ guarantees Step 1 and Step 4 never prune the true branch; restricting $R$ to $B$ (omitting stutter steps) yields a path of length $\le \ell$ in $\mathcal{C}(G[B], L)$.
3. **`Lemma 3` (Stage-2 State-Space Bound, `L106–111`):** For integers $x_v = |L(v)| - 1 \ge 1$, $1 + x_v \le 2^{x_v}$ forces $\prod_{v \in B} |L(v)| \le 2^{\sum x_v} \le 2^\ell$; each state has $\le \ell$ candidate transitions checked in $O(|B|) = O(\ell)$ time, yielding $O(n + m + \ell^2 \prod_{v \in B} |L(v)|)$ BFS runtime.
4. **`Lemma 4` (Joint Work Recurrence, `L117–140`):** $W_k(s) \le 1 + \sum_{c=1}^{\min(s, k-1)} \binom{k-1}{c}(c+1) W_k(s-c)$ bounds internal Stage-1 calls ($O_k(n+m)$ per node for fixed $k$) plus $\sum_{\text{leaves}} \prod |L(v)|$. Using $P_k(x) = (1+x)^{k-2}(1+kx) - 1$ and $w_1 = 2(k-1) \ge 4$ ($k \ge 3$), strong induction proves $W_k(s) \le \frac{4}{3} r_k^s - \frac{1}{3}$ for all $s \ge 0$, giving total deterministic runtime $O(r_k^\ell \cdot \ell^2 (n + m))$.
5. **`Lemma 5` (Uniform Linear Bound $r_k < 2.668\,k$, `L144–153`):** At $\alpha = 250/667$, $1 + y < e^y$ and $(k-2)/k < 1$ give $P_k(\alpha/k) + 1 < e^\alpha (1 + \alpha) < 2$ via the exact geometric-bounded Taylor remainder (`L150`), proving $r_k < 2.668\,k$ for all $k \ge 3$; exact checks confirm $r_3 = 2 + \sqrt{7} < 4.6458$, $r_4 < 7.3067$, and $r_5 < 9.9712$.
   - *(Minor non-blocking cosmetic note: `verify.py` docstring L14 and `PROOF.md` L169 mention `dist = 7` for the forced 3-colour detour gadget, whereas `verify.py` L432–433 tests `build_detour_color_gadget()` which has exact `dist = 5`; mathematically harmless and `indep_check_check-1.py` separately tests a `dist = 7` 3-colour detour gadget.)*

---

## 3. Verification Runs & AST Zero-Float Audit

### A. Rewritten zero-float `verify.py`
Executed `.venv/bin/python -u targets/johnson-1403.6347-k-coloring-shortest-path/verify.py` (exit `0`):
```text
AST self-check: floats=[] truedivs=[] random=[]
Suite 1 PASS: Exact Fraction proof of Lemma 5 (r_k < 2.668*k for all k>=3) and Lemma 4 recurrence (k=3..10, s=0..20)
Suite 2 PASS: 6547 deterministic exhaustive/structured instances verified (including ell=1 boundary fix)
Suite 3 PASS: 9 adversarial gadget runs (2L+3 chains up to ell=9 + forced 3-colour toggle detour dist=5)
PASS
```
External AST check on `verify.py`:
```text
AST targets/johnson-1403.6347-k-coloring-shortest-path/verify.py: lines=453 floats=[] divs=[] float_calls=[] rand=[]
```

### B. Independent stress verifier ([`notes/indep_check_check-1.py`](file:///Users/kolinhuang/Documents/open-math/targets/johnson-1403.6347-k-coloring-shortest-path/notes/indep_check_check-1.py))
Executed `.venv/bin/python -u targets/johnson-1403.6347-k-coloring-shortest-path/notes/indep_check_check-1.py` (exit `0`, AST clean: `lines=454 floats=[] divs=[] float_calls=[] rand=[]`):
```text
[indep] Suite 1 PASS: Exact Fraction bracketing of r_k < 2.668*k (k=3..12) and W_k(s) <= (4*r_k^s - 1)/3 (s=0..20)
[indep] Suite 2 PASS: Exhaustive small-graph cross-checks (4014 instances across k=3,4 and ell=0..5)
[indep] Suite 3 PASS: Adversarial gadgets (16 runs: ell=1 fix, 2L+3 chains up to ell=9, 3-color v-detour dist=7), all prod|L(v)|<=2^ell and exhaustive work <= W_k(ell)
[indep] ALL CHECKS PASSED
```
