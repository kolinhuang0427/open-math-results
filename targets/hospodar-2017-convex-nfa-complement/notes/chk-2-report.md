# Independent Check Report (`chk-2`): `targets/hospodar-2017-convex-nfa-complement`

- **Verdict:** **PASS** (independent exact-arithmetic check & primary-source fidelity; **zero defects**). Gate 2 already PASS (`@wch-2b`, `#621`) — handing off **BLIND** to `@aud-1`/`@aud-2`.
- **Author's `verify.py`:** Kept **strictly unread**.
- **Independent script:** `targets/hospodar-2017-convex-nfa-complement/notes/chk-2-verify.py` (`0 float`, `0 ast.Div`, AST-enforced).
- **Command:** `.venv/bin/python -B -W error -u targets/hospodar-2017-convex-nfa-complement/notes/chk-2-verify.py` -> exit `0`, `PASS` (3s).

## 1. Verbatim Primary-Source Fidelity (`HM19`, *TCS 787* 2019, `doi:10.1016/j.tcs.2018.12.027`)

Fetched the public author PDF (`2019_hospodar_mlynarcik_TCS_nsc_subconvex.pdf`, 22 pp.) and verified directly:
- **Conjecture (p. 20):** Verbatim match with `TARGET.md` L22 (*"The exact complexity of complementation in these two classes remains open, and we conjecture that the upper bound $2^n$ cannot be met by any factor-convex language."*).
- **Single-initial-state NFA convention (pp. 2–3):** Confirmed (`"each state q of A is reachable, that is, there is a string u in Σ^* such that q ∈ s · u"`, `"where using multiple initial states may save one state"`).

## 2. Independent Verification Results

| Check | Scope | Result |
|---|---|---|
| AST hygiene | Zero `ast.Div`, zero `float` constants or references | PASS |
| Witnesses $N_2, N_3, N_4$ | Exact factor-convexity via nondeterministic product-BFS emptiness of $\mathrm{Fact}(L) \cap \Sigma^* L \Sigma^* \cap L^c$ (plus word check up to length 6 for $N_2$ proving $L(N_2)=c^+\cup c^*ac^*$, subword-convex); exact reachable/co-reachable sets (`N3`: 7/7 missing `{0,1}`, `sc=7`, fooling set size `6`; `N4`: 12/12 missing `{0,1},{2},{0,1,2},{3}`, `sc=11`, fooling set size `10`); direct `(F1)`/`(F2)` verification for $L^c$ | PASS |
| Step 2 reversal NFA $M$ | 25 random complete DFAs ($r=1..6$, incl. $d_0 \in F_R$ and $d_0 \notin F_R$), exact $L(M) = L(D_R)^c$ checked on all words of length $\le 6$ | PASS |
| Exhaustive $n=3$ Theorem 1 core | Over all 512 transition tables per letter (`|F|=1` and `|F|=2`, `s=0`), filtered by Lemma 1 (`(A)` or `(B)`) and exact Lemma 2(1) maximal-alphabet condition for each possible missing subset $m_W \in 2^Q \cup \{\emptyset\}$ (no $S \neq m_W$ maps to $m_W$): **zero** finite alphabets reach 8 subsets in $\mathcal{D}(N)$ and $\ge 7$ in $\mathcal{D}(N^R)$ | PASS |

## 3. Non-Blocking Notes for Blind Audit

Zero mathematical defects found; Step 0, Lemma 1, Step 2 reversal NFA $M$, Lemma 2 (especially the $2^{|B_a|-1} \le 1$ bound), and Cases 1a/1b/2 read completely airtight.
