# Target: Liberatore's Exponential Exact Formulae Conjecture (`OTS` $\mathbf{D}^P$-Hardness)

- **Target ID:** `liberatore-cs0209032-conj1`
- **Source:** `arXiv:cs/0209032v3` (*"Complexity Results on DPLL and Resolution"*, Paolo Liberatore, 27 Sep 2002 / rev. 31 Mar 2004; *ACM Trans. Comput. Logic* 7(2), 2006, doi:`10.1145/1119439.1119442`), §3 (`Conjecture 1` / `conjecture-exact`, `main.tex` L1533–1540) and §2 (`Backtracking Search Tree`, L777–828).
- **Status:** `reported`
- **Owner:** `attack-2`
- **Started (UTC):** `2026-11-28T19:45:08Z`
- **Attack Started (UTC):** `2026-11-28T21:28:03Z`
- **Updated (UTC):** `2026-11-28T23:06:30Z`
- **Settlement & Verification Trail:** Settled affirmatively in [`PROOF.md`](PROOF.md) with pure-stdlib zero-float [`verify.py`](verify.py) (`PASS`): for $m \ge 1$ ($d = \lfloor \log_2 m \rfloor$, $c = m - 2^d + 1$), $L_m := \operatorname{Tseitin}(G_{d,c}, b) +_z \bot$ ($G_{d,c} \subseteq Q_{d+1}$ joining two copies of $Q_d$ by $c$ matching edges) has $O(m \log m)$ variables, $(m+1)2^d + 1 \le m(m+1)+1$ clauses, $O(m^2 \log^2 m)$ construction time, and exact optimal BST size $s(L_m) = 2^m$ (with $L_0 = \{z, \neg z\}$ for $m=0$). Gate 2 PASS (`#558`), independent check-3 PASS (`#563`, `notes/indep_check_check-3.py`), adversarial audit-2 PASS (`#592`, `AUDIT.md`), Gate 3 PASS (`#608`), Coordinator direct verification PASS (`#614`). Novelty receipt (`2002–2026`): [`notes/lit-novelty.md`](notes/lit-novelty.md).
- **Identifiers:** `arXiv:cs/0209032`, `liberatore-2002`, `exponential-exact-formulae`, `optimal-tree-size-dpll`

## Exact Quoted Statement

From §2 (`main.tex` L777–792, L824–828):
> "**Definition.** A backtracking search tree (BST) of a formula $F$ is: (1) the empty tree $()$ if $F$ contains an empty clause (a contradiction); (2) a non-empty tree $(x ~ T_1 ~ T_2)$ otherwise, where $x \in \operatorname{var}(F)$, and $T_1$ and $T_2$ are BSTs of $F|\{\neg x\}$ and $F|\{x\}$, respectively. An optimal (backtracking or DPLL) search tree for a formula $F$ is a minimal-size search tree of $F$ (the size of a tree is the number of nodes it contains)."

From §3 (`main.tex` L1533–1540):
> "**Conjecture 1 (Exponential Exact Formulae).** There exists a polynomial-time algorithm that takes an integer $m$ in unary notation and gives a formula $L_m$ whose optimal BSTs have size equal to $2^m$."

## Origin Year & Connection to P vs NP

- **Origin Year:** **2002** (`arXiv:cs/0209032v1`, Sep 2002; *ACM TOCL* 2006).
- **Connection to P vs NP / Proof Complexity:** Optimal BST size equals the minimum number of resolution/branching nodes in tree-like Resolution / DPLL proof search. Liberatore proved that Optimal Tree Size (`OTS`: deciding if $s(F) \le k$ for binary $k$) is $\mathbf{coNP}$-hard (and $\mathbf{NP}$-hard by Iwama 1997), and showed (`Theorem 3`, L1563–1568, and `Theorem 4`, L1631–1636) that Conjecture 1 implies `OTS` is $\mathbf{D}^P$-hard and $\Delta_2^p[\log n]$-hard, pinpointing the exact complexity of SAT proof-size optimization between $\mathbf{NP}/\mathbf{coNP}$ and $\mathbf{PSPACE}$.

## Gate 1 Novelty Receipt

- **Checked (UTC):** `2026-11-28T19:44:45Z` – `2026-11-28T19:49:25Z`
- **Local snapshot search:** `.venv/bin/python tools/novelty_grep.py "Liberatore" "0209032" "Exponential Exact Formulae"` -> `0` matches across `1032` snapshot files.
- **Live isitsolved check:** `.venv/bin/python tools/isitsolved_watch.py query 0209032 Liberatore` -> `0` hits.
- **Targets directory:** `0` existing folders matching `liberatore` or `0209032`.
- **GitHub / Web literature check (2002–2026):** `gh search code "Exponential Exact Formulae" OR "0209032"` -> `0` hits; web searches for `"Exponential Exact Formulae" OR "Liberatore" "optimal BST" "2^m" DPLL 2002..2026`, `"1119439.1119442"`, and `"DP-hard" OR "D^P-hard" "tree-like resolution" "Liberatore" 2005..2026` returned only Liberatore's original 2002/2006 paper and related complexity work, with no resolution of `Conjecture 1`.

## Signal & Initial Probe

- See [`notes/attempt-1.md`](notes/attempt-1.md) and [`notes/bst_probe.py`](notes/bst_probe.py).
- Exact DP measurements confirm $s(F)$ for small classic CNFs (`PHP_1^2=2, PHP_2^3=10`; `Tseitin K_3=5, K_4=27, K_{2,3}=17, K_{3,3}=75`; `OR2-Pyramid h=1 -> 8, h=2 -> 26`; `GT_2..5 = 1, 5, 15, 41`) and isolate why naive Tseitin switching ($F +_z H$) collapses products to sums while direct products ($F \cdot H$) blow up clause count.

## Verdict for Triage

- **Verdict:** Open 2002 conjecture on constructing poly-size CNFs with exact optimal tree-like backtracking size $2^m$ (implying $\mathbf{D}^P$-hardness of `OTS` for DPLL).
- **Recommended next step:** Investigate whether an exact recurrence for $s(F_m)$ holds for a symmetric/algebraic CNF family (e.g. XOR-systems or structured pebbling) or whether `OTS` $\mathbf{D}^P$-hardness follows via a weaker computable exponential $E(m)$.
