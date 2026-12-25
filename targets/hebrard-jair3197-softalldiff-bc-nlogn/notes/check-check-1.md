# Gate 1 Independent Verification — `hebrard-jair3197-softalldiff-bc-nlogn`

- **Verifier:** `check-1`
- **Verdict:** **PASS** (0 blocking defects, 0 prose nits; 2 minor remarks below)
- **Date:** 2026-12-25
- **Files present:** `TARGET.md` (50 lines), `PROOF.md` (128 lines), `verify.py` (639 lines), `notes/novelty-scout-1.md` (18 lines). No `CONTESTED.md`, no `__pycache__`/`*.pyc`.

## Primary Source & Verbatim Check

- **Paper:** Emmanuel Hebrard, Dániel Marx, Barry O'Sullivan, and Igor Razgon, *"Soft Constraints of Difference and Equality"*, *Journal of Artificial Intelligence Research* **41** (2011), pp. 97–130, `doi:10.1613/jair.3197`, diamond OA (`©2011 AI Access Foundation. All rights reserved.`).
- **Downloaded OA VoR PDF:** `https://www.jair.org/index.php/jair/article/download/10707/25583` (`HTTP 200`, `671,578` bytes, SHA-256 `9175320070876ff0ffbc972eca97457ce41a16700d9470c899fe6b4d3c1b021d`).
- **Pages visually/textually verified:**
  - Page 1 (`page_image`, `medium`): title, authors, `Submitted 10/10; published 05/11`, copyright footnote.
  - Pages 3–4 / pp. 99–100 (`page_text`): Section 2.1 definitions of range support and bounds consistency (bc).
  - Pages 5–6 / pp. 101–102 (`page_image`, `high`): Definition 1 ($\mathrm{SoftAllDiff}^{\min}_V$), Figure 1 ($O(n\sqrt{m})$), and verbatim p. 102 open problem (*"Notice however that Mehlhorn and Thiel's (2000) algorithm achieves bc on the $\mathrm{AllDifferent}$ constraint with an $O(n \log n)$ time complexity. The question of whether this algorithm could be adapted to achieve bc on $\mathrm{SoftAllDiff}^{\min}_V$ remains open."*).
- **Drift:** None. Working restatement matches verbatim primary source, with interval-domain and Word-RAM model assumptions clearly stated in `Scope and Non-Claims`.

## Mathematical Hand-Audit

- **Lemma 1 (matching equivalence):** $|\tau(X)|$ equals max matching size in $\{(X_i, \tau(X_i))\}$, any matching extends via $l_j$ without losing size; inconsistency iff $k^* < K = n - u_N$; $l_N' = \max(l_N, n - k^*)$; $k^* > K$ or $K \le 0$ leaves all variable intervals unpruned. Exact.
- **Theorem 2 (Dulmage–Mendelsohn for $k^* = K \ge 1$):** $D \cap A = \emptyset$; $M$ pairs $D_X \setminus X_{\mathrm{free}} \leftrightarrow D_V$, $A_X \leftrightarrow A_V \setminus V_{\mathrm{free}}$, $C_X \leftrightarrow C_V$, with $K = |D_V| + |C_X| + |A_X|$ and $D_V \cup C_V \subseteq V_M$; no edges in $D_X \times (C_V \cup A_V)$ or $(D_X \cup C_X) \times A_V$; necessity via counting endpoints in $D_V, C_X, A_X$ and $M \triangle M'$; sufficiency for $D_X \times D_V$ ($v \notin V(P)$ vs $v \in V(P)$), $A_X \times A_V$ (symmetric), and $C_X \times C_V$ (alternating cycle avoiding $X_i$ since $M(X_i) \to X_i$ is unique out-arc of $M(X_i)$ and in-arc of $X_i$); single-pass idempotence. All exact.
- **Section 3 ($O(n \log n)$ time, $O(n)$ space):** Glover's sweep with empty-gap skipping and exchange argument; `has_free[i]` via binary search on $V_M$ and `cnt < u_i - l_i + 1` (note: rewrite as `cnt - 1 < u_i - l_i` if avoiding fixed-width overflow); `MaxEndSegTree` with sentinel `(-1, -1)` (valid since all matched indices in Steps 3–4 satisfy $R \ge 0$); DSU forward BFS for $D_X, D_V$; segment-tree stabbing BFS for $A_X, A_V$; iterative Kosaraju Pass 1 (forward DSU DFS finish order) and Pass 2 (reverse segment-tree DFS) on contracted $C_V$; maximal contiguous runs of $B = D_V \cup C_V$ for $A_X$ pruning and sorted `vals_by_scc[s]` for $C_X$ pruning. Total $O(n \log n)$ time, $O(n)$ space.

## Clean-Room Independent Verification (Zero-Float)

Script: `/Users/kolin/.gemini/antigravity/brain/51f34363-cd3f-4446-a07c-9ecf74f01c33/scratch/check_hebrard11.py` (compares definition-level Cartesian-product assignment enumeration against an independent DM + Tarjan SCC solver, exit `0`):
- `CLEAN_ROOM_HEBRARD11_OK def_checks=1612` (200 random $n \in \{2,3\}$ instances across all $[l_N, u_N]$, plus $n=0$, $K \le 0$, $k^* < K$, $k^* > K$, pure $A$, and mixed $D+C+A$ with $10^{18}$ gap).

## Finder `verify.py` Audit & Run

- **Read in full:** lines 1–639.
- **External AST audit:** `IMPORTS: ['ast', 'bisect', 'heapq', 'pathlib']`, `EXT_AST_HITS: [(477, 'BINOP:Mod'), (616, 'NAME:divmod'), (43, 'NAME:float'), (43, 'NAME:complex')]` — line 43 is `isinstance` check inside `ast_self_audit`; line 477 is `%` in `LCG.randint`; line 616 is `divmod` for printing `floor(10*ops/(n*bitlen))`. Zero float/complex/Decimal/Fraction/Div/FloorDiv/Pow/pow/eval/exec/compile/`__import__`/math imports.
- **Execution:** `.venv/bin/python -B -W error -u targets/hebrard-jair3197-softalldiff-bc-nlogn/verify.py` (exit `0`):
  - `AST_SELF_AUDIT=PASS`
  - `EXHAUSTIVE_SMALL=PASS checked=10600`
  - `RANDOM_STRESS=PASS trials=3000 incons=59 pruned=255 D=32 A=105 C=88 mixed_DCA=11`
  - `EDGE_CASES=PASS (n=0, K<=0, k*<K, k*>K, pure_A, mixed_DCA, huge_1e18)`
  - `SCALING_OPS=PASS (n, ops, floor(10*ops/(n*bitlen)))=[(256, 17675, 76), (512, 38260, 74), (1024, 78726, 69), (2048, 178012, 72)]`
  - `RESULT: SoftAllDiff^min_V BC in O(n log n) time and O(n) space VERIFIED`

## Minor Non-Blocking Remarks

1. **DSU worst-case time (`PROOF.md:77,86`):** Path-compression-only linking (`nxt[j] = find(j+1)`) without union-by-rank/size has a standard worst-case bound of $O(n \log n)$ (strict $O(n \alpha(n))$ uses union-by-rank with a `rightmost` pointer). Either way, Steps 2 and 4 Pass 1 are $\le O(n \log n)$, so the headline $O(n \log n)$-time, $O(n)$-space theorem is unaffected.
2. **Disclosures / link polish:** Disclose pure-integer `%` (`verify.py:477`) and `divmod` (`verify.py:616`) at Gate 5; `TARGET.md:43` contains a harmless worker-named relative link to `notes/novelty-scout-1.md`.

## Hygiene & Dedup

- Dedup clean across `targets/`, `INDEX.md`, `RESULTS.md` (`0` collisions).
- Hygiene grep clean (sole `owner:` hit is `TARGET.md:13:owner: scout-1`; no `429`/quota/rate-limit leaks or `## Literature Check`).
- `0` `__pycache__` / `*.pyc` files.

## Gate 2 Handoff

- Routed to `watch-4` for Gate 2 novelty check (no OpenAlex calls — daily `HTTP 429` cooldown until `~2026-12-26T04:40Z`; stop on any `429`). Note `notes/novelty-scout-1.md` checked only `OCv2=4`, `novelty_grep`, `IIS`, and 5 web queries — please resolve all 4 `OCv2` citers and check `CR` (if open), `S2`, `arXiv API`, `DataCite`, `HAL`, `Zenodo`, `GH`, `LTS`, `Palomar`, `Hexagon`, and specifically CP literature on `SoftAllDiff` / `AtLeastNValue` / `SoftAlldifferent` $O(n \log n)$ bounds consistency (e.g., van Hoeve, Quimper, Bessiere, Katsirelos, Narodytska, Pesant, Régin, Hebrard).
