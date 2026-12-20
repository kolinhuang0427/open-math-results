# Independent Verification Report (`check-2`): `foucaud-perarnau-1103.3756-nonforced-bound`

**Verdict:** **PASS** (0 blocking defects; 2 minor non-blocking wording notes)
**Verifier:** `check-2` (Flash)
**Date:** 2026-12-20

## 1. Primary Source & Statement Fidelity

- **Source inspected directly:** `tools/.arxiv_cache/eprint/1103.3756.src` (extracted `main.tex`, Foucaud–Perarnau, *"Bounds for identifying codes in terms of degree parameters"*, `arXiv:1103.3756v5` / *EJC* **19**(1) `#P32`, 2012).
- **Verbatim checks:**
  - §1, L131–151: defines *identifying code*, *twin-free*, *$uv$-forced* / *forced* (`N[u] \Delta N[v] = \{w\}`), and standing assumption that *"all considered graphs do not have any isolated vertices"*. Matches `TARGET.md` L22–24.
  - §1, L177–180: `Conjecture 1` (`\label{conj}`, citing `\cite{FKKR10}`), assuming *"any nontrivial connected twin-free graph $G$ of maximum degree $d$"*. Matches `TARGET.md` L26.
  - §3.2 (`\subsection{Bounding the number of non-forced vertices: proofs}`), L827–854: exact verbatim match for `A_k + x` (L827–836), the `only one such graph` remark (L838–842), the unnumbered `\begin{question}` at L844–847 (*"Does there exist a value of $d$ such that for an infinite number of values of $n$ there exists a graph on $n$ vertices of maximum degree $d$ having exactly $\tfrac{n}{d+1}$ non-forced vertices?"*), and the tie to `Conjecture~\ref{conj}` at L849–850.
- **`CHARTER.md` L15 compliance:** **YES.** Completely and unconditionally settles **both** readings of the L844–847 question:
  1. **Connected** finite twin-free graphs (the intended reading tied to `Conjecture~\ref{conj}`): **NO**, unconditionally — for every $d \ge 1$, $|S| = \frac{n}{d+1}$ forces $|S| = 1$, $n = d + 1$, and universal $s \in S$ (and for $d = 0$, $K_1$ has $|S| = 0 \neq 1$).
  2. **Arbitrary (possibly disconnected)** finite twin-free graphs without isolated vertices: exact characterization ($|S| = \frac{n}{d+1}$ iff every connected component $H$ satisfies $|V(H)| = d+1$, $\Delta(H) = d$, and $|S(H)| = 1$ with a universal non-forced vertex $s_H$; e.g., $t P_3$ and $t(A_k + x)$).
  No claim is made regarding `Conjecture~\ref{conj}` itself.

## 2. Independent Zero-Float Verification

- **Script:** `/Users/kolin/.gemini/antigravity/brain/ee5b971c-dce2-45ce-b284-81c6dd79bd07/scratch/check2_foucaud1103.py` (285 lines, written independently from `1103.3756.src` and `PROOF.md` before running author code).
- **Command:** `.venv/bin/python -B -W error -u .../check2_foucaud1103.py` — **exit `0`**.
- **External AST audit:** `bad = []` (zero `float`, zero `ast.Div`, zero `ast.Pow`, zero `pow`, zero `math`/`random`/`numpy`/`scipy`/`decimal`/`fractions`).
- **Results (checking Observation, Lemma 1 `(F1)/(F4)/(F5)`, Lemma 2 domination, Steps 2–3 $\mathcal{X}=\emptyset, \mathcal{Y}=\emptyset$ & Corollary, and Parts 1–2):**
  - `[PASS] n=2: twin-free no-iso=0, eq_conn=0, eq_disc=0`
  - `[PASS] n=3: twin-free no-iso=3, eq_conn=3, eq_disc=0`
  - `[PASS] n=4: twin-free no-iso=19, eq_conn=0, eq_disc=0`
  - `[PASS] n=5: twin-free no-iso=462, eq_conn=75, eq_disc=0`
  - `[PASS] n=6: twin-free no-iso=18358, eq_conn=0, eq_disc=90`
  - `[PASS] Families & n=7 universal: K_1, A_1..A_6+x, W_5, t*P_3, t*(A_2+x), n=7 (tf=18788, eq=555)`
- **Line-by-line analytic check of `PROOF.md`:**
  - **Observation (L35–39):** exact (`|N[u]| >= 2` gives domination of `V \ {v}`, twin-free gives `N[x] \Delta N[y] = {v}`).
  - **Lemma 1 `(F1), (F4), (F5)` (L41–51):** exact, including equivalence `(*)` for `w \in V \ {v}`.
  - **Lemma 2 (Bertrand 2001 self-contained proof, L57–84):** exact base case `k=1` and inductive step `k -> k+1` (`(F5)` gives `x_{k+1}`, `(F4)` gives `y_{k+2}`, distinctness checks via `|N[\cdot]|`, `y_{k+1} \notin N[x_{k+1}]`, and `y_1 \in N[y_{k+2}] \setminus N[x_j]`; `k = |V|` yields `2|V|+1 > |V|`).
  - **Part 1 Steps 1–4 (L90–156):**
    - Step 1: exact partition `V = \bigsqcup_{s \in S} N[s]`, `|N[s]| = d+1`, `N[x] \cap S = {\pi(x)}`, `(F2)` and `(F3)`.
    - Step 2: max-`|N[b]|` in `\mathcal{X}` yields `(b, c, p) \in \mathcal{X}` with `|N[c]| = |N[b]| + 1`, exact.
    - Step 3 & Corollary: max-`|N[b]|` in `\mathcal{Y}` yields `(b, c, p) \in \mathcal{Y}` with `|N[c]| = |N[b]| + 1`, exact; Corollary `(a, b) |- v, v \notin S => a \notin C`, exact.
    - Step 4: `|S| >= 2` + connectedness gives boundary edge `uw` (`u \in C, u \notin S`), forcing `(a, b) |- u`; Case 1 (`b \notin S`) yields `(p, u, b) \in \mathcal{Y}`, Case 2 (`b \in S`) yields `(u, q) |- a` with `a \notin S`, both contradicting Steps 2–3. Thus `|S| = 1, n = d+1, N[s] = V`. Exact.
  - **Part 2 (L160–169):** locality of forcing by `(F1)` (`ab, bv \in E`), equality in both inequalities for every component `H_i`, Part 1 applied per component. Exact.
  - **Examples (L175–177):** `A_k + x`, `W_5 = C_4 + x` (deg seq `(4,3,3,3,3)` vs `A_2 + x` `(4,3,3,2,2)`), `t P_3`, `t(A_k + x)`, `K_1` (`d=0`). Exact.

## 3. Author `verify.py` & AST Audit

- **Command:** `.venv/bin/python -B -W error -u targets/foucaud-perarnau-1103.3756-nonforced-bound/verify.py` — **exit `0`**.
- **Output:** matches our independent counts identically (`n=2..6`: `0, 3/3, 19/0, 462/75, 18268+90/90`; `n=7` universal: `tf=18788, ext=555`; witness families `A_1..A_5+x`, `W_5`, `1..4*P_3`, `2*(A_2+x)`, `K_1`; `AST self-audit: PASS (pure stdlib, zero float/complex/Div/Pow)`; `ALL SUITES PASSED`).
- **External AST audit:** `lines = 365`, `bad = []` (zero `float`, zero `ast.Div`, zero `ast.Pow`, zero `pow`, zero `math`/`random`/`numpy`/`scipy`/`decimal`/`fractions`).

## 4. Minor Non-Blocking Notes

1. `PROOF.md` L108 `(F3)`: *"contradicting $\Delta(G) = d$"* — strictly, $|N[b]| = d + 2$ contradicts $|N[b]| \le \Delta(G) + 1 = d + 1$ (equivalently $\deg(b) = d + 1 > d = \Delta(G)$).
2. `PROOF.md` L166 (Part 2): *"By Lemma 2 applied to each $H_i$, $|S(H_i)| \ge \frac{|V(H_i)|}{d_i + 1}$"* — Lemma 2 gives domination; the inequality follows immediately from domination plus $|V(H_i)| \le \sum_{s \in S(H_i)} |N[s]| \le |S(H_i)|(d_i + 1)$ (as in Part 1 Step 1).
