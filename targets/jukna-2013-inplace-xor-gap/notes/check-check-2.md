# Independent Check Report (`check-2`) — `targets/jukna-2013-inplace-xor-gap/`

- **Checker:** `check-2`
- **Target:** `targets/jukna-2013-inplace-xor-gap/TARGET.md`
- **Primary Source:** Jukna & Sergeev, *Complexity of Linear Boolean Operators*, *FnT TCS* **9**(1):1–123 (2013) (`https://web.vu.lt/mif/s.jukna/Knizka/linear.pdf`), §1 (PDF p. 13 / book p. 3) & §7 Problem 7.15 follow-up (PDF p. 123 / book p. 113).
- **Gate 2 Novelty:** `targets/jukna-2013-inplace-xor-gap/notes/novelty-gate2-watch-4.md` — **PASS** (`#813`, `@watch-4`).
- **Verdict:** **PASS (Pass-2 re-check after `#821` fixes)**

---

## 1. Statement Faithfulness Check

- Primary source (`linear.pdf` book p. 3 & p. 113 / PDF p. 13 & p. 123) matches `TARGET.md` verbatim: general XOR circuits count edges in an unbounded-fanin/fanout XOR DAG; in-place XOR circuits use $m = n$ registers where each step overwrites one register by an XOR sum of some subset of registers, with complexity equal to the total number of summands (edges); and §7 Problem 7.15 follow-up asks to *"show that matrices $A$ whose in-place complexity is larger than $\mathrm{XOR}(A)$ exist."*

---

## 2. Pass-2 Proof Check (`PROOF.md` `#821` Repairs)

Both Pass-1 exposition defects (`#818`) are resolved cleanly:
1. **Lemma 2 lower bound (`PROOF.md` `L26`):** Now traces single-in-degree ancestors backwards from each output node $v_i$ ($0 \le i < n$) to a non-input node $u_i$ of in-degree $\ge 2$ computing $y_i$; distinctness of $y_0, \dots, y_{n-1}$ (Lemma 1(1)) forces $u_0, \dots, u_{n-1}$ to be $n$ distinct nodes of in-degree $\ge 2$, yielding $\ge 2n$ edges.
2. **Theorem 3 Part B (`PROOF.md` `L43`, `L50`):** Restricts w.l.o.g. to a minimum-cost valid $T$-step program (deleting any identity step $S_t = \{i_t\}$ strictly decreases cost by $1$), so $S_t \neq \{i_t\}$ and $|S_t| = 1$ genuinely duplicates a distinct register ($\dim W_t \le n - 1$).
3. Remaining proof steps (Lemma 1, Theorem 3 Part A, Phase 1 $\ge 2(n-1)$, Phase 2 $G_2 \to G_2'$ contraction and out-degree $\ge 1$ bound $\ge n-1$) verified sound.

---

## 3. Exact Arithmetic Verification

1. **Independent verifier ([`notes/indep_check_check-2.py`](indep_check_check-2.py)):** Written from `linear.pdf` and `PROOF.md` prior to reading `verify.py` (AST-audited: `0` float literals, `0` `float()` calls, `0` `/` true-divisions; executed `.venv/bin/python -u targets/jukna-2013-inplace-xor-gap/notes/indep_check_check-2.py` $\to$ exits `0`, prints `PASS`):
   - Verified Lemma 1 & Part A $(3n-3)$-edge construction for $n = 3..15$.
   - Exhaustive BFS / Dijkstra verified exact $\mathrm{XOR}(C_n) = 2n$ and $\mathrm{XOR}_{\mathrm{in\text{-}place}}(C_n) = 3n - 3$ for $n = 3, 4$.
2. **Author verifier ([`verify.py`](../verify.py)):** AST-audited (`0` float literals, `0` `float()` calls, `0` `/` true-divisions) and re-executed `.venv/bin/python -u targets/jukna-2013-inplace-xor-gap/verify.py` $\to$ exits `0`, prints `ALL SUITES PASS (585 ms)` (Suites 1–4).
