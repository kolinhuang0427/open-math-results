# Adversarial Pro Gate 3 Audit (`audit-2`) — `targets/kullmann-1408.0629-uhit-sed-minvdeg/`

- **Auditor:** `audit-2` (`Gemini Pro Next` / independent blind Pro Gate 3)
- **Target:** `targets/kullmann-1408.0629-uhit-sed-minvdeg/` (Oliver Kullmann & Xishun Zhao, *"Bounds for variables with few occurrences in conjunctive normal forms"*, `arXiv:1408.0629v1` 2014-08-04 / `v5` 2017-01-20, `main.tex` Section 8 `Question~\ref{que:surpminv}` `L3997–3999` and Section 12 `L4635`)
- **Verdict:** **PASS**

---

## 1. Primary-Source Statement & Definition Fidelity (`tools/.arxiv_cache/eprint/1408.0629/main.tex`)

Verified verbatim against `tools/.arxiv_cache/eprint/1408.0629/main.tex`:
- **Macros & Sets (`L94`, `L1130–1132`, `L1191`, `L2333`):** $\mathbb{N} = \{n \in \mathbb{Z} : n \ge 1\}$, `\Clash` $= \mathcal{HIT}$, `\Uclash` $= \mathcal{UHIT}$, `\Sed` $= \mathcal{SED}$.
- **Definitions (`L2349–2367`, `L2410–2417`, `L2475–2508`, `L2578–2595`, `L3646–3650`):**
  - Clash-free clauses $C \cap \overline{C} = \emptyset$, hitting clause-sets $\mathcal{HIT}$ ($C \cap \overline{D} \ne \emptyset$ for distinct $C, D \in F$), unsatisfiable hitting clause-sets $\mathcal{UHIT} = \mathrm{Usat} \cap \mathcal{HIT}$ (for $F \in \mathcal{HIT}$, $F \in \mathcal{UHIT} \iff \sum_{C \in F} 2^{-|C|} = 1$, equivalently $\mathrm{fals}(C)$ partitions $\{0, 1\}^n$).
  - Multi-clause-set restriction $F[W]$ with $c(F[W]) = |\{C \in F : \mathrm{var}(C) \cap W \ne \emptyset\}|$ for $F \in \mathrm{Cls}$ (`L2491`, `L2583`), $\mathrm{surp}(F) = \min_{\emptyset \ne W \subseteq \mathrm{var}(F)} (c(F[W]) - |W|)$ for $n(F) > 0$, $\mathcal{SED} = \{F \in \mathrm{Cls} : \mathrm{surp}(F) = \delta(F)\}$ (`L3647`), $\mu\mathrm{vd}(F) = \min_{v \in \mathrm{var}(F)} \mathrm{vd}_F(v)$, and optimality bound $\mathrm{surp}(F) \le \mu\mathrm{vd}(F) - 1$ (`L2591`).
- **Verbatim Open Question (`que:surpminv`, `L3997–3999` & `L4635`):** *"is there for every $k \in \mathbb{N}$ an $F \in \mathcal{UHIT} \cap \mathcal{SED}$ with $\mathrm{surp}(F) = k$ and $\mu\mathrm{vd}(F) = k + 1$?"* Matches `TARGET.md` and `PROOF.md` verbatim with zero statement drift.

---

## 2. Adversarial Line-by-Line Mathematical Audit (`PROOF.md` `L1–93`)

- **Lemma 1 (`L19–32`, Hall triangular dyadic partition):**
  - Base cases $r = 2$ ($N = 2$: $(0, 0)$) and $r = 3$ ($N \in \{3, 4, 5, 6\}$: $(0,0,0), (0,0,1), (0,1,1), (0,0,2)$) verified directly.
  - Inductive step $r \to r + 1$ for $r \ge 3$ covers all $N \in [r+1, 2^{r+1}-2]$ via the exhaustive partition:
    - Case 1 ($N \le 2^r - 1$): $N - 1 \in [r, 2^r - 2]$, prepending $0$ preserves $a_j \le j$.
    - Case 2 ($N \ge 2^r + r$): $N - 2^r \in [r, 2^r - 2]$, appending $a_r := r \le r$.
    - Case 3 ($2^r \le N \le 2^r + r - 1$): $N' = N - 2^{r-1} \in [2^{r-1}, 2^{r-1} + r - 1] \subseteq [r, 2^r - 2]$ precisely because $r + 1 \le 2^{r-1}$ holds for all $r \ge 3$ (equality at $r = 3$), appending $a_r := r - 1 < r$.
  - Sorting $(a_0, \dots, a_{r-1})$ non-decreasingly yields $(d_0, \dots, d_{r-1})$ with $d_t \le t$ (since $\{a_0, \dots, a_t\}$ supplies $\ge t + 1$ entries $\le t$) and $d_0 = 0$.
- **Theorem 2 (`L38–93`, explicit all-$k$ construction $F_k \in \mathcal{UHIT} \cap \mathcal{SED}$):**
  - $k = 1$: $F_1 = A_1 = \{\{1\}, \{-1\}\} \in \mathcal{UHIT} \cap \mathcal{SED}$, $\delta = \mathrm{surp} = 1$, $\mu\mathrm{vd} = 2$.
  - $k \ge 2$: $m = \lfloor k/2 \rfloor + 1 \ge 2$; least $n \ge 3$ with $2^{n-1} - m \ge n - 1$ always exists and puts $N = 2^r - m \in [r, 2^r - 2]$ ($r = n - 1 \ge 2$).
  - Descending cursor $c_r = 2^r$, $c_j = c_{j+1} - 2^{d_j}$ maintains $2^{d_j} \mid c_j$ inductively (since $d_{j-1} \le d_j \le r - 1 < r$), so $I_j = [c_j, c_j + 2^{d_j})$ are pairwise disjoint dyadic subcubes partitioning $\{m, \dots, 2^r - 1\}$ with corresponding non-empty clash-free clauses $C_j^{(0)}$ over $\mathrm{var}(C_j^{(0)}) = \{d_j + 2, \dots, n\}$.
  - $F_{-1}$ ($m$ full clauses with $-1$) and $F_{+1}$ ($m$ full clauses with $+1$ for odd $k = 2m - 1$, or $m - 1$ clauses with merged $P = \{+1, +3, \dots, +n\}$ omitting only variable $2$ for even $k = 2m - 2$) are disjoint from each other and from $F_0$, giving $n(F_k) = n$, $c(F_k) = (n - 1) + (k + 1) = n + k$, and $\delta(F_k) = k$.
  - **$\mathcal{UHIT}$ (`L70–75`):** Every assignment $(\alpha_1, y) \in \{0, 1\} \times \{0, \dots, 2^{n-1}-1\}$ falsifies **exactly one** clause in $F_k$; hence $F_k \in \mathrm{Usat}$ and pairwise distinct clauses have disjoint falsifying sets, forcing pairwise clashing ($F_k \in \mathcal{HIT}$).
  - **Hall bijection & $\mu\mathrm{vd}(F_k) = k + 1$ (`L77–83`):** $d_j \le j \implies v = j + 2 \in \{d_j + 2, \dots, n\} = \mathrm{var}(C_j^{(0)})$ gives a bijection $v \mapsto C_{v-2}^{(0)}$ from $\{2, \dots, n\}$ onto $F_0$ with $v \in \mathrm{var}(C_{v-2}^{(0)})$, and $d_0 = 0 \implies \{2, \dots, n\} = \mathrm{var}(C_0^{(0)})$. Hence $\mathrm{vd}_{F_k}(1) = k + 1$, $\mathrm{vd}_{F_k}(2) \ge 1 + k = k + 1$, and $\mathrm{vd}_{F_k}(v) \ge k + 2$ for $v \in \{3, \dots, n\}$, yielding $\mu\mathrm{vd}(F_k) = k + 1$.
  - **$\mathcal{SED}$ (`L85–93`):** Exhaustive case split over nonempty $W \subseteq \{1, \dots, n\}$ ($W = \{1\}$, $W = \{2\}$, $W = \{1, 2\}$, and remaining $W$ where $W$ contains $1$ or some $v \ge 3$, thus touching all $k + 1$ clauses of $F_{-1} \cup F_{+1}$ plus at least $|W \cap \{2, \dots, n\}|$ distinct clauses of $F_0$ via the Hall bijection) proves $\delta(F_k[W]) \ge k$ for all $\emptyset \ne W \subseteq \{1, \dots, n\}$, with equality at $W = \{1\}$ and $W = \{1, \dots, n\}$.

---

## 3. Direct Verification, AST Audit, and Novelty Check

- **Target `verify.py`** (`.venv/bin/python -u targets/kullmann-1408.0629-uhit-sed-minvdeg/verify.py`): `EXIT=0`, `PASS` (Suites 0–3: AST clean, Lemma 1 exhaustive `r=2..12` = `8,100` pairs, exhaustive `UHIT` + all $2^n - 1$ subset `SED` + `minvdeg == k+1` for `k=1..80`, `UHIT` + Hall matching + `minvdeg == k+1` for `k=81..300`).
- **Independent `notes/indep_check_check-3.py`** (`.venv/bin/python -u targets/kullmann-1408.0629-uhit-sed-minvdeg/notes/indep_check_check-3.py`): `EXIT=0`, `ALL INDEP_CHECK_3 SUITES PASS` (`4,017` Lemma 1 cases `r=2..11`, exhaustive $2^n$ truth-table partition + Kraft + pairwise HIT + $2^n - 1$ subset `SED` + `mu-vd == k+1` for `k=1..90`, structural checks `k=91..250`).
- **Independent AST audit (both scripts):** `ISSUES: []` (zero floats, zero `ast.Div`, zero `float()`/`round()`, zero `random`).
- **Novelty Check:** Independent `search_web` checks plus `notes/watch-3-prior-art.md` and `notes/novelty-gate2-watch-6.md` confirm `arXiv:1408.0629v5` (no journal version) `Question que:surpminv` remained genuinely open through November 2026.

---

## 4. Gate 3 Verdict

**PASS** — `targets/kullmann-1408.0629-uhit-sed-minvdeg/` is completely airtight, independently verified with pure-integer scripts, verbatim-faithful to `arXiv:1408.0629v5`, and genuinely novel. Cleared for publication.
