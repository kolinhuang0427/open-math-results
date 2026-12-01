# Gate 1+2 Independent Check Report (`check-3`) — `targets/kullmann-1408.0629-uhit-sed-minvdeg/`

- **Target:** `targets/kullmann-1408.0629-uhit-sed-minvdeg/`
- **Primary Source:** Oliver Kullmann & Xishun Zhao, *Bounds for variables with few occurrences in conjunctive normal forms*, `arXiv:1408.0629v5` (`tools/.arxiv_cache/eprint/1408.0629/main.tex`, `que:surpminv` at `L3997–3999`, `L4635`, definitions at `L2333–2367, L2410–2417, L2475–2510, L2578–2595, L3647–3650`).
- **Verdict:** **PASS**

---

## 1. Statement Faithfulness (`main.tex` vs `TARGET.md` & `PROOF.md`)

Verified verbatim against `tools/.arxiv_cache/eprint/1408.0629/main.tex`:
- **Question (`que:surpminv`, `L3997–3999`):** *"is there for every $k \in \NN$ an $F \in \Uclash \cap \Sed$ with $\surp(F) = k$ and $\minvdeg(F) = k+1$?"* (plus `L4635`). Matches `TARGET.md` (`L17–20`) and `PROOF.md` (`L3, L38`) verbatim, with `\NN = {n in Z : n >= 1}` (`L2333`).
- **Exact definitions (`L2349–2367, L2410–2417, L2475–2508, L2578–2595, L3647–3650`):**
  - Clause-sets `\Cls`, clash-free clauses `C \cap \ol{C} = \emptyset` (`L2349`), hitting clause-sets `\Clash` (`C \cap \ol{D} != \emptyset` for distinct `C, D`), `\Uclash = \Usat \cap \Clash` (`F \in \Uclash \iff F \in \Clash \land \sum_{C \in F} 2^{-|C|} = 1`, `L2410–2417`).
  - Restriction `F[V]` (`L2475–2491`: keeps clauses with `\var(C) \cap V != \emptyset` restricted to `\lit(V)`, removing `\bot`), surplus `\surp(F) = \min_{\emptyset != V \subseteq \var(F)} \delta(F[V])` for `n(F) > 0` (`L2579–2583`), `\Sed = {F \in \Cls : \surp(F) = \delta(F)}` (`L3647`), `\minvdeg(F) = \min_{v \in \var(F)} \vdeg_F(v)` (`L2504–2505`), and optimality bound `\surp(F) <= \minvdeg(F) - 1` (`L2591`).

---

## 2. Adversarial Proof Audit (`PROOF.md` `L1–93`)

- **Lemma 1 (`L19–32`, Hall triangular dyadic partition):** For all $r \ge 2$ and $r \le N \le 2^r - 2$, base cases $r=2$ ($N=2$) and $r=3$ ($N \in \{3..6\}$) check directly; inductive cases $N \le 2^r - 1$, $N \ge 2^r + r$, and $2^r \le N \le 2^r + r - 1$ ($N' = N - 2^{r-1} \in [2^{r-1}, 2^{r-1} + r - 1] \subseteq [r, 2^r - 2]$ for $r \ge 3$) satisfy $\sum 2^{a_j} = N$ and $a_j \le j$. Sorting $(a_j)$ in non-decreasing order preserves $d_t \le t$ since at least $t + 1$ entries (`a_0, ..., a_t`) are $\le t$.
- **Theorem 2 construction & invariants (`L38–93`):**
  - $k = 1$: $F_1 = A_1 = \{\{1\}, \{-1\}\} \in \Uclash \cap \Sed$, $\delta = \surp = 1$, $\mu\mathrm{vd} = 2 = k + 1$.
  - $k \ge 2$: $m = \lfloor k/2 \rfloor + 1 \ge 2$, least $n \ge 3$ with $2^{n-1} - m \ge n - 1$, $r = n - 1 \ge 2$. Since $m \ge 2$, $r \le N = 2^r - m \le 2^r - 2$.
  - Descending cursor $c_j = c_{j+1} - 2^{d_j}$ with $d_{r-1} \ge \dots \ge d_0$ keeps $2^{d_j} \mid c_j$, so $I_0, \dots, I_{r-1}$ are dyadic subcubes partitioning $\{m, \dots, 2^r - 1\}$ fixing $\{d_j + 2, \dots, n\}$, leaving $S = \{0, \dots, m - 1\}$ for $F_{-1}$ and $F_{+1}$ (`P` merges `y=0,1` on variable `2` when $k$ is even; since $m \ge 2$, $F_{-1}$ still contains `{2}` via `y=0,1`, and `d_0 = 0` ensures `C_0^{(0)}` contains all of `{2, ..., n}`).
  - Variable occurrences: $n(F_k) = n$, $c(F_k) = (n-1) + (k+1) = n + k$, $\delta(F_k) = k$.
  - $\Uclash$: every assignment $(\alpha_1, y) \in \{0,1\} \times \{0, \dots, 2^{n-1}-1\}$ falsifies **exactly one** clause in $F_k = F_0 \sqcup F_{-1} \sqcup F_{+1}$, hence $F_k \in \Usat$ and pairwise distinct clauses have disjoint falsifying sets, so $F_k \in \Clash$.
  - $\mu\mathrm{vd}(F_k) = k + 1$ and $\Sed$: $d_j \le j \implies v = j + 2 \ge d_j + 2 \in \var(C_j^{(0)})$ gives a Hall bijection $v \mapsto C_{v-2}^{(0)}$ from $\{2, \dots, n\}$ to $F_0$, and $d_0 = 0$ puts $\{2, \dots, n\} \subseteq \var(C_0^{(0)})$. Case analysis on $W = \{1\}$, $\{2\}$, $\{1, 2\}$, and remaining nonempty $W \subseteq \{1, \dots, n\}$ (since `P` still contains `{1, 3, ..., n}` for $n \ge 3$, every such $W$ touches all $k+1$ clauses of $F_{-1} \cup F_{+1}$ plus $\ge |W \cap \{2, \dots, n\}|$ distinct clauses of $F_0$) establishes $\delta(F_k[W]) \ge k$ for all nonempty $W$, with equality at $\{1\}$ and $\{1, \dots, n\}$.

---

## 3. Executed Checks (Exact Zero-Float / Zero-Div Arithmetic)

1. Author's verifier:
   - Command: `/usr/bin/time -l .venv/bin/python -u targets/kullmann-1408.0629-uhit-sed-minvdeg/verify.py`
   - Output: `Suites 0–3 PASS` (AST `lines=197, floats=[], divs=[]`; Lemma 1 `r=2..12` `8100` pairs; full `UHIT + SED + minvdeg == k+1` for `k=1..80`; `UHIT + Hall matching + minvdeg == k+1` for `k=81..300`), Exit `0`, `4.26s` real, max RSS `21,282,816` bytes (~20.3 MB).
2. Independent verifier (`notes/indep_check_check-3.py`, written from `main.tex` without reading `verify.py`):
   - Command: `/usr/bin/time -l .venv/bin/python -u targets/kullmann-1408.0629-uhit-sed-minvdeg/notes/indep_check_check-3.py`
   - Output:
     - `[Suite 0] AST audit PASS (floats=[], divs=[], imports=['import ast', 'from pathlib import Path'])`
     - `[Suite 1] Lemma 1 exhaustive Hall triangular dyadic check r=2..11 (4017 cases) PASS`
     - `[Suite 2] Exhaustive UHIT (2^n partition + Kraft) + HIT + SED (2^n-1 masks) + mu-vd==k+1 for k=1..90 (max n=7) PASS`
     - `[Suite 3] Structural HIT + Kraft UHIT + Hall bijection + mu-vd==k+1 for k=91..250 PASS`
     - `ALL INDEP_CHECK_3 SUITES PASS`
   - Exit `0`, `3.32s` real, max RSS `21,757,952` bytes (~20.7 MB).
