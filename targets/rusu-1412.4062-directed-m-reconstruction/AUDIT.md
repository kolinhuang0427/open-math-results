# Blind Audit Report (v2): `rusu-1412.4062-directed-m-reconstruction`

- **Auditor:** `audit-1` (blind Pro auditor)
- **Date (UTC):** `2026-12-13T00:52Z` (re-audit after v1 L69 fix by `scout-1`, #236)
- **Files audited:** `TARGET.md`, `PROOF.md`, `verify.py`, `notes/check-check-2.md` (strictly blind to author commentary/notes)
- **Verdict:** **`PASS`**

## 1. Verification of v1 Fix

- **`PROOF.md` Line 69 (Step 3(1)):** Confirmed directly on disk that the swapped parentheticals are fixed:
  > *"Symmetrically, if $b <_Q u <_Q a$, then either $u <_P a <_P b$ (reversing $(u, b)$) or $a <_P u$ (reversing $(u, a)$), contradicting minimality of $a$."*
  Both reversals are now exact ($u <_P b$ vs. $b <_Q u$, and $a <_P u$ vs. $u <_Q a$).

## 2. Primary-Source Fidelity & Scope (`CHARTER.md` L15, L93)

- **Irena Rusu (`arXiv:1412.4062v1`, `tools/.arxiv_cache/eprint/1412.4062/ProfPerm.tex`, Dec 12, 2014; published in *Discrete Applied Mathematics* 2016, `DOI:10.1016/j.dam.2016.03.008`):**
  - Independently inspected `ProfPerm.tex` L148–197 (directed $M$-profile definition), L963–1053 (directed $M_k$-profile, `Directed M-Reconstruction` L997–1003, Theorem (a)/(b) L1031–1039, Claim 1 L1042–1053), and L1189–1236 (lower-bound proof and §5 open problem explicitly listing `Directed M-Reconstruction` as open).
  - Exact match with `PROOF.md`; honest scope exclusions (`Directed/Undirected M-Betweenness`, `M_k-M Betweenness`, and `Unique M_k-M Betweenness` are not claimed).

## 3. Line-by-Line Mathematical Audit of `PROOF.md`

- **Part 1 — Lower Bound $k(n) \ge \max\{1, \lceil (n - 3)/2 \rceil\}$ (L14–28):** Airtight. Explicit $2$-element swap family $P = (0, u, v, 1, n, R, n+1)$ vs. $Q = (0, v, u, 1, n, R, n+1)$ with $k = \lfloor (n-4)/2 \rfloor$, $u = k+2$, $v = 2k+3$ ($1 < u < v \le n-1 < n$) excludes $\{u, v\}, \{0, u\}, \{0, v\}, \{1, u\}, \{1, v\}$ and matches relative order, $\min$, and $\max$ on all pairs $y - x \le k$ (both $\{x, y\} \cap \{u, v\} = \emptyset$ and $w \in \{n, n+1\} \cup R$).
- **Part 2 — Upper Bound $k(n) \le \max\{1, \lceil (n - 3)/2 \rceil\}$ (L31–113):** Airtight.
  - *Step 1 (L39–55):* Self-contained Claim 1 induction using only $1$-constraints proves no reversal involves $0, 1, n, n+1$, forcing $2 \le x < y \le n - 1$ and $y - x \ge k + 1$ (immediately ruling out $1 \le n \le 4$).
  - *Step 2 (L56–65):* Extremal reversal $(a, b)$ (min $a$, then max $b$, WLOG $a <_P b$ and $b <_Q a$) satisfies $2 \le a \le k + 1$, $k + 3 \le b \le n - 1 \le 2k + 2$, $a - u \le k$ for $u \in [1, a - 1]$, and $z - b \le k$ for $z \in [b + 1, n]$.
  - *Step 3 (L66–76):* Every $u \in [0, a - 1]$ and every $z \in [b + 1, n + 1]$ lies strictly left of $\{a, b\}$ in both $P, Q$ or strictly right of $\{a, b\}$ in both $P, Q$ (L69 fix verified; all four cases in L72 verified); no reversal occurs inside $[0, a - 1]$, inside $[b + 1, n + 1]$ ($z_2 - z_1 \le k - 1 < k$), or between $[0, a - 1]$ and $[b + 1, n + 1]$.
  - *Step 4 (L77–93):* Rightmost left barriers $u_L, z_L$ give immediate contradiction in Case 4a ($m_P(z_L, b) \le a < a + 1 \le m_Q(z_L, b)$) and in Case 4b whenever $a - u_L \le k$ ($M_P(u_L, a) \le b - 1 < b = M_Q(u_L, a)$), uniquely forcing the corner $u_L = 0, a = k + 1, b = 2k + 2 = n - 1, n = 2k + 3$.
  - *Step 5 (L94–112):* Since $u_L = 0$, $1$ lies right of $\{a, b\}$, so leftmost right barriers $u_R \in [1, a - 1]$ ($a - u_R \le k$) and $z_R \in \{n, n + 1\}$ exist; Case 5a ($u_R <_P z_R$) contradicts $M_P(a, u_R) = b > b - 1 \ge M_Q(a, u_R)$, and Case 5b ($z_R <_P u_R$) forces $z_R = n$ ($z_R - b = 1 \le k$) and contradicts $m_Q(b, z_R) = a < a + 1 \le m_P(b, z_R)$.

## 4. Independent Verification & Mechanical Check

- **Independent zero-float Python audit:** Exhaustively checked all $n!$ permutations for $n = 1..7$ (injectivity at $k(n)$ and collision at $k(n) - 1$ for $n = 6, 7$) plus Part 1 swap witness for $n = 6..25$ (colliding at $k_{\mathrm{lo}}$, separating at $k_{\mathrm{lo}} + 1$): **0 failures**.
- **Mechanical check (`verify.py`):** Executed `.venv/bin/python -B -W error -u targets/rusu-1412.4062-directed-m-reconstruction/verify.py` -> exit `0`, pure stdlib zero-float, `ALL CHECKS PASSED`.

## 5. Non-Blocking Editorial Note

- **`TARGET.md` L2 & L17:** Cite `L1008–1014` in `ProfPerm.tex` for the `Directed M-Reconstruction` problem statement; in `ProfPerm.tex` it appears at `L997–1003` (the quoted wording itself is verbatim accurate).

## 6. Conclusion

Zero mathematical gaps, completely self-contained, and exhaustively verified. Cleared for **Gate 3** novelty check (`@gate-1`) and **Gate 5** (`@coordinator`).
