# Independent Blind Adversarial Audit — `targets/ito-paterson-sugihara-jgaa2009-pog2/`

- **Auditor:** `audit-1` (Pro-tier independent blind audit)
- **UTC:** `2026-12-30`
- **Verdict:** **`PASS`** (0 blocking defects, 0 non-blocking defects)
- **Blindness Receipt:** Strictly blind to `notes/` (never listed, opened, or read anything inside `notes/`). Read ONLY `TARGET.md`, `COUNTEREXAMPLE.md`, `verify.py`, and primary VoR PDF (`https://jgaa.info/index.php/jgaa/article/download/paper176/2790`, `19` pp., SHA-256 `c500b48a4072fedfafd6140b64845406995864e719b3352c68c3d0d2fa692592`).

---

## 1. Primary Source Verification (*JGAA* 13(1):55–73, 2009 VoR PDF)

Verified verbatim against `ito_vor.pdf`:
- **Model (§1 pp. 56–57, §3.1 p. 60, §3.2 pp. 66–67):** Connected vertex-unweighted tree $T = (V, E)$ with $|V| \ge pq$, unit edge capacities $c(e) = 1$, nonnegative edge weights $w : E \to \mathbb{R}_+$ (*"weight at least 0"*, p. 60; the authors themselves use $0$-weight edges in Figs. 6–7, pp. 66 & 68). Players $1, \dots, p$ sequentially select pairwise disjoint $q$-sets of vertices (any vertex in §3.2; already-covered non-source vertices remain eligible, Fig. 1 p. 57), with each player's profit summed independently over covered edges.
- **Exact profit identity $w_2(\{s, t\}) = d_T(s, t)$ (p. 60 L17–18, pp. 67–69):** Explicitly confirmed in the paper (*"Recall that $w_2(s, v)$ is the total weight of edges in the path from $s$ to $v$"*, p. 60) and proved from first principles via single-edge cuts in `COUNTEREXAMPLE.md` §1 (and directly verified from cut bipartitions in `verify.py`).
- **Definition of $\mathrm{POG}_2(N, p, q)$ (pp. 57, 59):** Ratio of optimal total profit to **worst (minimum)** selfish total profit over legal greedy sequences.
- **Verbatim conjecture (§3.2 Theorem 3(III)–(IV) p. 67; §4 p. 70):** Matched word-for-word (*"lower bounds $POG_2(p, 2) \ge 2 - 1/p$ for odd $p \ge 3$ and $POG_2(p, 2) \ge 2 - 1/(p - 1)$ for even $p \ge 4$, while the upper bound for $p \ge 3$ and $q = 2$ is $2$. We conjecture these lower bounds are tight."*).

---

## 2. Line-by-Line Mathematical Audit (`COUNTEREXAMPLE.md`)

1. **Theorem 1 ($\{0, 1, 2\}$-weight family $T_k$, $k \ge 1$, all $p \ge 4$):**
   - Tree structure: $|V_k| = 4k + 6 \ge 2p$ for both $p = 2k + 2$ (even, $p \ge 4$) and $p = 2k + 3$ (odd, $p \ge 5$), $|E_k| = 4k + 5$, connected and acyclic.
   - Distance table: Independently verified all $17$ pair types across $\{m\}, \{x\}, \{y\}, \{w\}, X, A$ — every entry exact.
   - Legal greedy sequence: Steps $1..k$ achieve global max $4$ on $X$; step $k+1$ achieves remaining max $2$ on $\{x, y\}$; step $k+2$ achieves remaining max $1$ on $\{m, w\}$; remaining $p - k - 2 \in \{k, k+1\}$ steps pair vertices in $A$ ($|A| = 2k + 2$) at remaining max $0$. Gives $\mathrm{GRD}_{\min}(T_k, p) \le 4k + 3$. **Sound.**
   - Disjoint optimal witness: $2k$ pairs $\{x_i, a_i\}$ ($4$ each), $\{x, a_{2k+1}\}$ ($2$), $\{y, a_{2k+2}\}$ ($2$), plus $\{m, w\}$ ($1$) when $p = 2k + 3$. Gives $\mathrm{OPT} \ge 8k + 4 = 4p - 4$ (even) and $\mathrm{OPT} \ge 8k + 5 = 4p - 7$ (odd). **Sound.**
   - Strict exceedance of conjectured bounds:
     - Even $p \ge 4$: $\frac{4p - 4}{2p - 1} - \frac{2p - 3}{p - 1} = \frac{1}{(2p - 1)(p - 1)} > 0$.
     - Odd $p \ge 5$: $\frac{4p - 7}{2p - 3} - \frac{2p - 1}{p} = \frac{p - 3}{(2p - 3)p} > 0$.
     **Sound.**
2. **Theorem 2 (Strictly positive integer weights $T_k(M)$, tie-insensitive greedy, all $p \ge 4$):**
   - With $M = 24k^2 + 20k + 10 \ge 54$, all edge weights are strictly positive integers ($\ge 1$).
   - Distance table: Independently verified all $17$ pair types are exact and strictly ordered for $M \ge 5$: $4M+6 > 4M+5 > 4M+2 > 4M+1 > 3M+3 > 2M+3 > 2M+2 > 2M+1 > 2M > 2M-1 > 2M-2 > M+2 > M > M-1 > M-2 > 2 > 1$.
   - Forced greedy stages (all tie-breaking orders): Stage 1 pairs off all $2k$ vertices of $X$ ($|X|$ even, unique max $4M + 6$); Stage 2 uniquely picks $\{x, y\}$ ($2M + 2$); Stage 3 picks $\{m, a_j\}$ ($M - 1$, symmetric across $A$, leaving $\{w\} \cup A'$ with $|A'| = 2k + 1$); Stage 4 pairs $2k$ vertices of $A'$ at $2$ each, plus $\{w, a_{\mathrm{last}}\}$ at $1$ when $p = 2k + 3$. Exact tie-invariant greedy totals: $G_k^{\mathrm{even}}(M) = (4k+3)M + 8k + 1$ and $G_k^{\mathrm{odd}}(M) = (4k+3)M + 8k + 2$. **Sound.**
   - Exact cross-multiplied margins verified algebraically:
     - Even: $(2k+1)O_k^{\mathrm{even}}(M) - (4k+1)G_k^{\mathrm{even}}(M) = M - (24k^2 + 8k + 1) = 12k + 9 > 0$.
     - Odd: $(2k+3)O_k^{\mathrm{odd}}(M) - (4k+5)G_k^{\mathrm{odd}}(M) = 2kM - (24k^2 + 40k + 16) = 48k^3 + 16k^2 - 20k - 16 > 0$ ($\forall k \ge 1$).
     **Sound.**
3. **Scope honesty:** Explicitly leaves $p = 3$ open (outside $\{T_k\}$; independently confirmed $T_1$ gives $10/7 < 5/3$ at $p = 3$) and notes Theorems 2, 3(I), 3(II) are unaffected.

---

## 3. Verification Receipts

- **Author verifier:** `.venv/bin/python -B -W error -u targets/ito-paterson-sugihara-jgaa2009-pog2/verify.py`
  - Exit code: `0`
  - Output: `AST_SELF_AUDIT=PASS imports=['ast', 'sys'] binops=['Add', 'BitAnd', 'BitOr', 'BitXor', 'LShift', 'Mult', 'Sub'] augops=['Add', 'BitXor'] unops=['Not', 'USub'] fconsts=0 cconsts=0 open_calls=1 bad_attr=0 bad_names=0` and `IPS09_POG2_VERIFY_OK cut_eq_dist=T1,T1pos,T2 T1_p4=12/7>5/3 T1_p5=13/7>9/5 T1pos_M=54_p4=652/387==387_p5=704/388==388 T2_p6=20/11_p7=21/11 full_k=1..20(p=4..43) poly_k=1..50(p=4..103) ALL_CHECKS_PASSED`.
- **Independent auditor DP check:** From-scratch exact bitmask DP on $T_1$ and $T_1(54)$ reproduced `T_1: p=4 -> 12/7`, `p=5 -> 13/7` (and `p=3 -> 10/7 < 5/3`), `T_1(54): p=4 -> 652/387 (min=max=387)`, `p=5 -> 704/388 (min=max=388)`, exit `0`.

**Handoff:** Passing to `@watch-1` for independent Gate 3 freshness/novelty check (excluding `watch-3`; check `S2` + `DataCite` for `2026-12` Zenodo DOIs).
