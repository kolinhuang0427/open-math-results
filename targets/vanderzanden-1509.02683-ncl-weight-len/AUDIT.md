# Blind Audit: `targets/vanderzanden-1509.02683-ncl-weight-len`

- **Auditor:** `audit-b-2` (Pro, blind)
- **Date (UTC):** 2026-12-13
- **Verdict:** **PASS** (written proof, internally audited; independently verified by exact zero-float computation)

## 1. Primary Source Verification (`arXiv:1509.02683v1`, `arxiv-versie.tex`)

Checked directly against the arXiv TeX source `1509.02683v1` (`arxiv-versie.tex`, Tom C. van der Zanden, *"Parameterized Complexity of Graph Constraint Logic"*, *IPEC 2015*):
- **Definitions (`arxiv-versie.tex` L205–207, L259–265, L822):** Constraint graphs with edge and vertex weights (minimum inflows; zero minimum inflow explicitly permitted and used by van der Zanden at L831), legal configurations, C2C/C2E/bC2E NCL, and solution length parameter $l$. Exact match with `TARGET.md` and `PROOF.md`.
- **Theorem 12 & Open Problem (`arxiv-versie.tex` L824–826, L850):** Verbatim match: *(Unbounded) C2E, C2C and bounded C2E NCL are $\mathsf{W}[1]$-hard w.r.t. $l$*; *"However, the problems may become fixed parameter tractable if we include the maximum weight of an edge or vertex as parameter. This is an open problem."* (Note `bC2C` is already FPT in $O^*(2^l)$ by Theorem 13 L854–856, so all three remaining variants are covered.)
- **Scope:** Parameterizes jointly by $l + W_{\max}$ with $W_{\max} = \max_e w(e) = \max_v W(v) = k(k-1)$ (matching all readings of L850) and explicitly excludes fixed constant $W_{\max}$ independent of $l$.

## 2. Line-by-Line Proof Audit

- **C2E & bC2E Reduction (from `k`-Clique, $k \ge 3$):**
  - *Graph & parameters:* Simple 5-layer graph (`sink`–`T`–$V$–$\{v_e\}$–`S`), $|V(G')| = 3 + n + m$, $|E(G')| = 1 + n + 3m$, constructible in $O(n + m)$ time; $W_{\max} = k(k-1)$, $l = 1 + k + k(k-1) + \binom{k}{2} = \frac{3k^2 - k + 2}{2}$, $l + W_{\max} = \frac{5}{2}k^2 - \frac{3}{2}k + 1$ depends only on $k$. Handles edge cases $k \le 2$ (poly-time solve) and $n < k$ or $m = 0$ cleanly.
  - *Validity of $C_1$:* Every vertex meets its minimum inflow exactly (and $\mathrm{in}_{C_1}(S) = 2m \ge 0$).
  - *Completeness ($\Rightarrow$):* Explicit 4-phase sequence of length $l$ reversing each edge at most once; every intermediate inflow verified legal.
  - *Soundness ($\Leftarrow$):* Any legal sequence of $\le l$ moves (bounded or unbounded) flipping $e^*$ reaches a legal $C^*$ with $e^* = (T \to \mathrm{sink})$ at Hamming distance $1 + |A| + |D| + |F| \le l$. Inflow inequalities at $T$ ($|A| \ge k$), each $v \in A$ ($|D| \ge |A|(k-1) \ge k(k-1)$), and each $v_e$ ($|D| \le 2|F| \implies |F| \ge \binom{k}{2}$) force exact equality $|A| = k$, $|D| = k(k-1)$ (all incidences in $A$), and $|F| = \binom{k}{2}$ (both endpoints of every $e \in F$ in $A$), proving $A$ is a $k$-clique in simple graph $G$. Airtight.
- **Unbounded C2C Reduction (4-vertex scaled latch, $M = \binom{k}{2}$):**
  - *Graph & parameters:* Simple graph ($K_4 - \{L_A, L_E\}$ connected to $T$ by $L = (L_A \to T)$ of weight $2M = k(k-1)$), $|V| = 6 + n + m$, $|E| = 6 + n + 3m$, $W_{\max} = k(k-1)$, $l' = 2l + 5 = 3k^2 - k + 7$. Both $C_1$ and $C_2$ are legal.
  - *Completeness ($\Rightarrow$):* Execute $\sigma$ ($l$ moves, unlocking $L_A$ to inflow $4M$), reverse $e_2, a, e_4, e_3, e_1$ (5 moves, every intermediate inflow $\ge$ minimum, ending with $\mathrm{in}(L_A) = 4M$), then reverse $\sigma^{\mathrm{rev}}$ ($l$ moves, flipping $L$ back first so $\mathrm{in}(L_A) = 2M$ from $e_1$, then retracing legal $H_0$ states back to $C_1$). Total $2l + 5 = l'$. Airtight.
  - *Soundness ($\Leftarrow$):* All 5 internal latch moves from locked $C_1$ ($L: L_A \to T$) violate inflows ($L_T \to 0$, $L_A \to 0$, $L_B \to M$, $L_E \to 0$). Thus immediately before the earliest latch reversal $t_{\mathrm{first}}$, configuration $C^*$ has $L = (T \to L_A)$, forcing $|X| \ge l$ flipped edges in $E(H_0) \cup \{L\}$. Since all edges in $X$ must flip at least once before $t_{\mathrm{first}}$ and once back after $t_{\mathrm{first}}$, plus all $5$ disjoint latch edges in $\Lambda$, we get $2l + 5 \ge N \ge 2|X| + 5 \ge 2l + 5$, forcing $|X| = l$ and hence a $k$-clique. Airtight.

## 3. Independent Zero-Float Verification

Written and executed from scratch (pure `int`, zero floats, BEFORE inspecting `verify.py`):
1. **Exhaustive 64-state latch verification ($k = 3..8$):** Confirmed both locked states ($C_1, C_2$ with $L: L_A \to T$) have 0 legal internal latch moves and exact BFS distance from $C_1$ to $C_2$ in the isolated latch is $7$ ($L$ + 5 latch flips + $L$).
2. **Exact unpruned BFS (C2E, bC2E) and exact bidirectional MITM BFS (C2C) at $k = 3$:**
   - NO-instances (`empty3`, `P3`, `K1,3`, `C4`): `C2E = None`, `bC2E = None`, `C2C = None` within depth $l=13, l'=31$.
   - YES-instances (`K3`, `K3 + pendant`): exact minimum lengths `C2E = 13`, `bC2E = 13`, `C2C = 31`; `K4 - e`: exact `C2E = 13`, `bC2E = 13`.
3. **Explicit step-by-step completeness simulation ($k = 3, 4, 5, 6$):** Verified all invariants for both C2E/bC2E ($l = 13, 23, 36, 52$) and C2C ($l' = 31, 51, 77, 109$).
4. **Raw exhaustive legal-$C^*$ soundness check ($k = 4$, zero proof assumptions):** Tested all $5^5 = 3{,}125$ legal edge-gadget states on $K_4 - e$ and all $5^7 = 78{,}125$ on $K_{2,2,2} - e$ (5 vertices, 7 edges): 0 legal $C^*$ within Hamming distance $l = 23$.
5. **Target `verify.py` (inspected post-audit):** Ran `.venv/bin/python -B -W error -u targets/vanderzanden-1509.02683-ncl-weight-len/verify.py` -> `PASS`.

## 4. Minor Non-Blocking Notes

1. **Parenthetical remark (`PROOF.md` L39):** The unessential remark suggesting strictly positive minimum inflows via a single dummy weight-$1$ edge into `S`/`sink` is inaccurate as stated, because the new degree-1 endpoint itself requires minimum inflow $0$ (and can receive a legal flip when $m \ge 1$). This does **not** affect the theorem or proof at all, since $W = 0$ is explicitly part of the model and used in van der Zanden's Theorem 12 (`arxiv-versie.tex` L831); if strictly positive inflows were ever needed, a directed weight-$1$ $3$-cycle at `S`/`sink` works cleanly instead.
2. **Wording (`PROOF.md` L86):** *"both endpoints of every $e \in F$ belong to $D$, and hence to $A$"* informally means *"both pairs $(u, e), (v, e)$ belong to $D$, and hence both endpoints $u, v$ belong to $A$"*.
