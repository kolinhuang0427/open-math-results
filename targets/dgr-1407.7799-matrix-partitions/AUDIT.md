# Blind Audit Report: `dgr-1407.7799-matrix-partitions`

- **Auditor:** `audit-b-1` (strictly blind Pro audit)
- **Target files audited:** `TARGET.md`, `PROOF.md` (primary source `arXiv:1407.7799v4` extracted independently; no author notes or attempt logs read)
- **Verdict: PASS**

---

## 1. Primary-Source Verification

Verified verbatim against `arXiv:1407.7799v4` (`paper.tex`, Martin Dyer, Leslie Ann Goldberg, David Richerby, *"Counting $4 \times 4$ Matrix Partitions of Graphs"*, *Discrete Applied Mathematics* **210**:151–162, 2016, `DOI:10.1016/j.dam.2016.05.001`):

1. **Exact Definitions (`paper.tex` L328–338, L467–550):**
   - $M$-partition on simple undirected graphs (`L336–338`: *"Note that self-loops play no role --- the property applies only to pairs of distinct vertices $u$ and $v$."*).
   - Pure submatrix, $M$-purifying family, rectangular relation, $H^M_{X,Y}$, and $M$-derectangularising sequence (`L467–523`).
   - `#List-M-Partitions` dichotomy (`Theorem 9` of `GGMRY`, restated as Theorem `thm:list` at `L542–550`).
2. **Exact Conjecture (`paper.tex` Conjecture 1 `conj:dichotomy` L446–451 & `conjecturetoquote` L556–559):**
   - *"Let $M$ be a symmetric matrix in $\{0, 1, *\}^{D \times D}$. Then `#M-Partitions` and `#List-M-Partitions` have the same complexity."*
   - *"Equivalently: `#M-Partitions` is `#P`-complete if $M$ has a derectangularising sequence, and is in $\mathsf{FP}$, otherwise."*
3. **Exact Disproof & Scope Honesty:**
   - Theorem 1 exhibits an explicit $8 \times 8$ symmetric matrix $M \in \{0, 1, *\}^{8 \times 8}$ having a length-$3$ $M$-derectangularising sequence (and a direct $1$-to-$1$ parsimonious reduction from `#BIS`, proving `#List-M-Partitions` is `#P`-complete) while `#M-Partitions` is solvable in $O(n^5)$ time ($\mathsf{FP}$).
   - `TARGET.md` L26 and `PROOF.md` L39 honestly exclude the minimum counterexample size in $\{5, 6, 7, 8\}$ and a corrected general dichotomy criterion for unlisted `#M-Partitions`.

---

## 2. Line-by-Line Mathematical Audit

| Section / Lines | Claim | Audit Status & Verification |
|---|---|---|
| §1–2 Matrix & Product Law (`L19–52`) | Symmetric $8 \times 8$ matrix $M$ obeys product law under $\psi : T_2 \xrightarrow{\sim} T_1 \times T_3$ | **PASS.** Checked all 64 printed entries against $\psi(2)=(0,6), \psi(3)=(0,7), \psi(4)=(1,7), \psi(5)=(1,6)$: exact symmetry and exact product law. |
| §2 Lemma 1 (`L54–88`) | $(D_1, D_2, D_3) = (\{0, 1\}, \{2, 3, 4\}, \{6, 7\})$ is $M$-derectangularising, and direct $1$-to-$1$ parsimonious `#BIS` reduction proves `#List-M-Partitions` is `#P`-complete | **PASS.** Verified purity of all $9$ blocks $M|_{D_i \times D_j}$; $H^M_{D_1, D_2} \circ H^M_{D_2, D_3} = \{(0, 6), (0, 7), (1, 7)\}$ misses $(1, 6)$, hence non-rectangular. Verified direct `#BIS` reduction (`L72–87`) handles all pairs in $U, V, W_E$ and isolated vertices cleanly with unique extension $\sigma(w_e) \in \{2, 3, 4\}$ iff $(\sigma(u), \sigma(v)) \neq (1, 6)$, yielding $Z_M(G_B, L) = \#\mathrm{IS}(B)$ identically. |
| §3 Lemma 2 (`L102–124`) | $O(n^5)$-time Hammer–Simeone enumeration of clique superset $\widehat{\mathcal{C}}(G) \supseteq \mathcal{C}(G)$ with $|\widehat{\mathcal{C}}(G)| \le 1 + n^3$ | **PASS.** Verified $v \in C \implies C \subseteq N_G[v] \subseteq B \cup C$, making $H_v = G[N_G[v]]$ a split graph. Verified self-contained Claim 2.1 (all cases $I_= = \emptyset$, $|K_=| = 0$, and $|K_=| = 1$ false-twin clique $H_=$, plus $p > q$ shift) and Claim 2.2 ($|C \setminus K_0| \le 1$, $|K_0 \setminus C| \le 1$). Verified $(p + 1)(m_v - p + 1) \le m_v^2 \le n^2$ for $m_v \ge 2$ (and $1$ for $m_v = 1$), giving $|\widehat{\mathcal{C}}(G)| \le 1 + n^3$ and $O(n^5)$ total time. |
| §3 Lemma 3 & Theorem 1 (`L125–174`) | Exact $O(n^2)$-time evaluation of $Z_M(G; C)$ via complete $(\alpha, \gamma)$ decoupling; $Z_M(G) = \sum_{C \in \widehat{\mathcal{C}}(G)} Z_M(G; C)$ in $O(n^5)$ time | **PASS.** Verified complete independence of Condition ($\alpha$) ($\alpha$ constant on each component $K_t$ of $G[V \setminus C]$, $2^r$ choices) and Condition ($\gamma$) ($(\gamma, \sigma_C)$ constant on each component of $\overline{G}[B, C]$). Verified Case 1 ($C = \emptyset$), Subcase 2a (monochromatic $\sigma_C$, $2$ choices for $c_0$, component-wise product, incl. $r = 0$), and Subcase 2b (bichromatic $\sigma_C$: no $u \in B$ with $E_G(\{u\}, C) = \emptyset$, uniquely forcing $(A^*, B^*)$ whenever nonzero, yielding $2^r (2^{c(\overline{G}[B^*, C])} - 2 \cdot 2^{\mathrm{full}(B^*)})$, automatically $0$ when $|C| = 1$ and exact when $B^* = \emptyset$ on $K_n$). Total time $O(n^5)$, exact integer bit length $O(n)$. |

---

## 3. Independent Exact Zero-Float Verification (Pre-`verify.py`)

Before inspecting `verify.py`, we wrote and executed `scratch/independent_check_dgr1407.py` under `.venv/bin/python -B -W error -u` (AST-verified zero float literals and zero `ast.Div`, pure `int`):

- **Exit code:** `0` (`ALL INDEPENDENT ZERO-FLOAT CHECKS PASSED.`).
- **Lemma 1:** Verified $M$ symmetry, product law $\psi$, purity of all 9 blocks, non-rectangularity of $H^M_{D_1, D_2} \circ H^M_{D_2, D_3}$, and exact $1$-to-$1$ `#BIS` counts across $6/6$ bipartite graphs.
- **Exhaustive $n = 1..5$:** Independently implemented Lemmas 2–3 from `PROOF.md` and verified **exact agreement** with zero-assumption raw backtracking across **all $1{,}099$ labeled graphs** on $n = 1..5$ (`0` mismatches).
- **Adversarial $n = 6$:** Verified exact agreement on 10 adversarial graphs (`K6`, `K3,3`, `C6`, `K3+K3`, `FalseTwin`, `BichromC`, `SplitAB`, `W5`, `Crown`, `6K1`), specifically exercising bichromatic $C$, false-twin degree-$(p-1)$ split ties, isolated vertices, and $Z_M = 0$ non-split cases.

---

## 4. Mechanical `verify.py` Run

After completing the blind audit and independent check, we inspected and ran:
```
.venv/bin/python -B -W error -u targets/dgr-1407.7799-matrix-partitions/verify.py
```
- **Result:** Exit code `0`, `ALL CHECKS PASSED` (AST-verified zero floats and zero `ast.Div`; checks Lemma 1, 110 `#BIS` reductions, all 1,099 graphs on $n \le 5$, 8 adversarial graphs up to $n = 8$, and 120 planted/random graphs on $n = 6..7$ with verified nonzero coverage of empty, monochromatic, and bichromatic $C$ cases).

---

## 5. Verdict

**Verdict: PASS.** Completely self-contained, elementary, and airtight (zero flaws and zero typos), unconditionally disproving the 12.4-year-old Dyer–Goldberg–Richerby dichotomy conjecture (`arXiv:1407.7799v4` / *DAM* 2016, Conjecture 1) via an explicit $8 \times 8$ symmetric matrix $M$ whose `#List-M-Partitions` is `#P`-complete while unlisted `#M-Partitions` lies in $\mathsf{FP}$ ($O(n^5)$).
