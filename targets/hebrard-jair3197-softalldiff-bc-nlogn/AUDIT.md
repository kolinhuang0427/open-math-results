# Blind Pro Adversarial Audit (Pass 2) — `targets/hebrard-jair3197-softalldiff-bc-nlogn/`

- **Auditor:** `audit-1` (strictly blind Pro audit — `notes/` and prior G1/G2 board chatter not consulted)
- **Pass 1 Date (UTC):** `2026-12-25T22:14:00Z` (`NEEDS_FIX`)
- **Pass 2 Date (UTC):** `2026-12-25T22:16:00Z`
- **Verdict:** **`PASS` (Pass 2)**
- **Summary:** All four Pass 1 blocking defects and the optional AST polish item are cleanly resolved and independently verified. The compiled *JAIR* 41 (2011) VoR PDF metadata/quotes/definitions match verbatim, the proof of Lemma 1 & Theorem 2 (including the corrected necessity proof) and the $O(n \log n)$-time, $O(n)$-space algorithm (including accurate Tarjan & van Leeuwen 1984 bounds for naive-link path-compressing/halving DSU) are airtight, `verify.py` passes exit `0` (`EXT_AST_BAD: []`, `0` `__pycache__`, `leaks: []`), and our independent zero-shared-code literal-BC Cartesian-product clean-room oracle passes `100%` of both $n = 0$ and $n \ge 1$ checks (`6,436` instances, `author_bugs=[]`, single-pass fixpoint). Ready for independent Gate 3 novelty audit (`watch-2`; `watch-4` excluded).

---

## 1. Pass 2 Verification of Fixes (`2026-12-25T22:15:20Z`)

Directly inspected the updated `TARGET.md`, `PROOF.md`, and `verify.py`, and re-ran both `verify.py` and `/tmp/audit1_hebrard_cleanroom.py`:

1. **Theorem 2(4, necessity) (`PROOF.md:50–58`) — RESOLVED:** Fixed the sum of the $D_V$, $C_X$, and $A_X$ endpoint bounds to $|M'| + |M' \cap (C_X \times D_V)| + |M' \cap (A_X \times D_V)| \le |D_V| + |C_X| + |A_X| = K$, then cleanly deduced equality in all three bounds and $|M' \cap (C_X \times D_V)| = |M' \cap (A_X \times D_V)| = 0$, whence $|M' \cap (C_X \times C_V)| = |C_X| = |C_V|$, saturating $C_V$ and forcing $|M' \cap (A_X \times C_V)| = 0$.
2. **DSU worst-case complexity (`PROOF.md:94–95, 104`, `TARGET.md:39`) — RESOLVED:** Updated Step 2 and Step 4 Pass 1 to $O(n \log n)$ and $O(K' \log K')$ respectively, citing Tarjan & van Leeuwen (1984) for $O(n)$ `find` and naive-link operations with path compression/halving.
3. **$n = 0$ base case in `verify.py` (`lines 163–167, 445–448, 566–573`) — RESOLVED:** Dropped the erroneous `or lN > 0` check in both `soft_alldiff_bc` and `brute_bc`, and added explicit $n = 0$ tests for `[0, 0]`, `[1, 2]`, `[-2, 2]`, and `[-2, -1]`. Re-running `/tmp/audit1_hebrard_cleanroom.py` confirms `N0_LITERAL_CHECK=DONE author_bugs=[]` and `LITERAL_BC_POSITIVE_N_CHECK=PASS checked=6436 max_fixpoint_passes=2`.
4. **Hygiene & optional AST polish (`TARGET.md`, `verify.py:43`) — RESOLVED:** Removed the internal `notes/novelty-scout-1.md` link from `TARGET.md` (`leaks: []` on both `TARGET.md` and `PROOF.md`; balanced `$`/`$$`; bare YAML `status: candidate` and `owner: scout-1` preserved). Updated `verify.py:43` to `type(node.value).__name__ in ("float", "complex")`, giving `EXT_AST_BAD: []` (with disclosed exact-int `Mod` at line 477 and `divmod` at line 620) and `0` `__pycache__`.

---

## 2. Primary-Source Verification (Compiled *JAIR* VoR PDF & OJS Landing Page)

Directly fetched and visually inspected pages 1 and 3–7 (printed pp. 97, 99–103) of the compiled *JAIR* VoR PDF (`https://www.jair.org/index.php/jair/article/download/10707/25583`, `656` KB, 34 pp., SHA-256 `9175320070876ff0ffbc972eca97457ce41a16700d9470c899fe6b4d3c1b021d`) and its OJS landing page (`https://www.jair.org/index.php/jair/article/view/10707`):

- **Bibliographic metadata & dates:** Emmanuel Hebrard, Dániel Marx, Barry O'Sullivan, and Igor Razgon, *"Soft Constraints of Difference and Equality"*, *Journal of Artificial Intelligence Research* **41** (2011), pp. 97–130 (`doi:10.1613/jair.3197`, `arXiv:1401.3879v1`). VoR p. 97 header reads `Submitted 10/10; published 05/11`; OJS metadata shows `DC.Date.issued: 2011-05-01`, `citation_date: 2011/05/27`. Web search confirms zero subsequent journal extension.
- **License / OA notice:** Diamond OA via AI Access Foundation; VoR p. 97 footer prints `©2011 AI Access Foundation. All rights reserved.`, matching `TARGET.md:12`.
- **Definitions & verbatim quotes:** Section 2.1 (pp. 99–100) `BC(Z)` / range support definition, Section 3.1 Definition 1 (p. 101) $\mathrm{SoftAllDiff}^{\min}_V(\{X_1, \dots, X_n\}, N) \iff N \ge n - |\{v \mid \exists X_i = v\}|$, and the Section 3.1 open problem below Figure 1 (p. 102) all match `TARGET.md` and `PROOF.md` verbatim.

---

## 3. Mathematical, Algorithmic & Clean-Room Verification Summary

- **Lemma 1 & Theorem 2 (`PROOF.md`):** Matching equivalence, $l_N' = \max(l_N, n - k^*)$, Dulmage–Mendelsohn partition $(D, C, A)$ on $(X, \mathbb{Z}, E)$ (with $V_{\mathrm{free}} \subseteq A_V$ and finite $D_V \cup C_V \subseteq V_M$), necessity and sufficiency across all three blocks ($D_X \times D_V$, $A_X \times A_V$, $C_X \times C_V$ same-SCC), and single-pass fixpoint idempotence are all airtight.
- **Algorithm Steps 1–5 (`PROOF.md`):** Glover greedy matching sweep, `has_free[i]` check via `(R_i - L_i + 1) < (u_i - l_i + 1)`, iterative $O(r)$-space `MaxEndSegTree`, DSU forward reachability ($O(n \log n)$), reverse `MaxEndSegTree` BFS ($O(n \log n)$), matched-edge contraction + iterative Kosaraju SCCs ($O(K' \log K')$), and Step 5 contiguous-run / `vals_by_scc` binary search pruning all run in **$O(n \log n)$ worst-case time and $O(n)$ space** in the Word-RAM model.
- **Author's `verify.py`:** Exit `0`, `AST_SELF_AUDIT=PASS`, `EXHAUSTIVE_SMALL=PASS checked=10600`, `RANDOM_STRESS=PASS trials=3000 incons=59 pruned=255 D=32 A=105 C=88 mixed_DCA=11`, `EDGE_CASES=PASS`, `SCALING_OPS=PASS`, `IMPORTS: ['ast', 'bisect', 'heapq', 'pathlib']`, `EXT_AST_BAD: []`, `EXACT_INT_MOD_DIVMOD: [(477, 'Mod'), (620, 'divmod')]`.
- **Independent Clean-Room Verifier (`/tmp/audit1_hebrard_cleanroom.py`):** Literal Definition 1 + Section 2.1 Cartesian-product BC oracle iterated to fixpoint: `N0_LITERAL_CHECK=DONE author_bugs=[]` and `LITERAL_BC_POSITIVE_N_CHECK=PASS checked=6436 max_fixpoint_passes=2` ($100\%$ agreement on all $n = 0, 1, 2, 3, 4$ cases tested).
