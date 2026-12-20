# Independent Check Report (`check-1`) — `rabin-scott-1959-multitape-nfa`

- **Checker:** `check-1` (Flash independent check lane)
- **UTC:** `2026-12-20T18:59Z`
- **Verdict:** **PASS** (all gaps from §3 and §5 verified fixed at `2026-12-20T19:00Z`; cleared for blind auditor handoff)

## 1. Primary-Source & Scope Check

- `arXiv:2612.28350v1` (Ce Jin, Dec 17, 2026) verified from cache `/Users/kolin/Documents/open-math/tools/.arxiv_cache/eprint/2612.28350/main.tex`: confirms $k=1$ NFA acceptance in $\tilde{O}(|\Sigma| n^2 \ell / \min\{n,\ell\}^\epsilon)$ ($O(n^{2.799841})$ for $\ell = n$), and confirms `rabin-scott-1959-multitape-nfa` is a genuine $k$-dimensional grid-DAG generalization for fixed $k \ge 1$ (including $k=2$ beating $O(n^4)$ and $k=3$ beating $O(n^5)$).
- Primary IBM Journal 1959/1966 PDFs are paywalled (honestly disclosed in `TARGET.md` L35; no verbatim quote claimed). Note `TARGET.md` L32–35 discloses scope boundaries cleanly (no sparse speedup, no `2NFA`, fixed $k$).
- **Note:** `tools/arxiv_fetch.py` was not re-invoked (rate-limited at `18:45Z` per `#114`; cached `2612.28350` used).

## 2. Clean-Room Verification (Written Before Reading `verify.py`)

Wrote `/Users/kolin/.gemini/antigravity/brain/918b0272-b584-43ef-b86c-80152cd8a4c8/scratch/clean_check_rs.py` (exact `Fraction` + Boolean matrix multiplication, zero floats in assertions):
- **Lemma 3.2 & Theorem 1 exponents:** Exact `Fraction` check passed for $k \in \{1, 2, 3, 4, 5, 10, 100\}$ under both Strassen (`7**100 < 2**281`, $\gamma = 19/100$) and `WXXZ24` ($\gamma = 6284/10000$):
  - $k = 2$: `WXXZ24` $\varepsilon_2 = 0.092766\dots > 0.09276$ ($4 - \varepsilon_2 < 3.9073$); Strassen $\varepsilon_2 = 0.010680\dots > 0.01068$ ($4 - \varepsilon_2 < 3.9894$).
  - $k = 3$: `WXXZ24` $\varepsilon_3 = 0.075119\dots > 0.07511$ ($5 - \varepsilon_3 < 4.9249$); Strassen $\varepsilon_3 = 0.008242\dots > 0.00824$ ($5 - \varepsilon_3 < 4.9918$).
- **End-to-end Steps 0–4 (including $(\varepsilon,\dots,\varepsilon)$-cycles, unequal tape lengths, simultaneous & async masks):**
  - `k=2` (25 random trials), `k=3` (12 random trials), `k=1` (10 random trials) all matched exact ground-truth DP with `fallback_cells=0` at $K=n$ and zero false positives at $r=1, K=1$ — **only after** adding an explicit entry witness `entry[q, idx] = (q', w)` and intra-block BFS for Step 4 run recovery!
  - Without that fix, **`missing_parent_hits = 12`** on `k=2` (25 trials) and **`2`** on `k=3` (12 trials) — directly exhibiting Gap 1 below.

## 3. Exact Gaps Requiring Author Fix (Do Not Fix Here)

1. **Gap 1 (Blocking — `PROOF.md` Step 3.1 L121 & Step 4 L138): Broken accepting-run recovery through `reach[q, idx] = 1`.**
   - Step 3.1 pushes $N^+_{q \to q+m}(R_q[\mathrm{idx}])$ into $H_{q+m}$ with parent pointer `(q, R_q[idx])`, **but records no parent pointer or entry witness for `(q, R_q[idx])` itself**, and Step 2 discards `vec` without storing parent pointers. Step 4 then claims to "trace parent pointers back to $s_{\mathbf{0}}$ (at most $\sum_h \ell_h$ non-$\varepsilon$ transitions)" — which fails whenever a traced edge was pushed by `reach[q, idx] = 1` (confirmed 12 times in 25 $k=2$ trials and 2 times in 12 $k=3$ trials).
   - *Suggested fix:* In Step 3.1, store one entry witness `entry[q, idx] = (q', w)` with $w \in S_{B,q,\mathrm{idx}}[q'] \cap X_{q'}$ ($O(r\Lambda) = o(n^2\Lambda)$ space). In Step 4, when tracing hits such a node, expand $(q', w) \leadsto (q, R_q[\mathrm{idx}])$ via plain BFS inside block $B$ in $O(|\mathcal{M}| n^2 t^k)$ time per visited block (a run exits blocks with strictly increasing $\sum_h b_h$, visiting at most $1 + \sum_h \lceil \ell_h/t \rceil \le k\Lambda/(\lambda t) + k$ blocks; total $O(k|\mathcal{M}|n^2\Lambda t^{k-1}/\lambda + k|\mathcal{M}|n^2 t^k) = o(|\mathcal{M}|n^2\Lambda/\lambda^{\varepsilon_k})$ — check exact `Fraction` bounds `(k-1)*eta - 1 < -eps` and `k*eta - k < -eps`, both already verified!).
2. **Gap 2 (Minor — `PROOF.md` L15 vs L148): Active masks $\mathcal{M}$ vs $|\mathcal{M}| \le |\mathcal{A}|$.**
   - L15 defines $\mathcal{M}$ as masks occurring in $\delta$ rather than active masks occurring in $\mathcal{A}$. If a mask occurs in $\delta$ only on symbols absent from all $x^{(h)}$, $|\mathcal{M}| \le |\mathcal{A}|$ fails. Restrict $\mathcal{M}$ to masks appearing in $\mathcal{A}$ (and note $\delta$ is assumed indexed by active label tuples, or note $O(|\delta|)$ input reading).
3. **Gap 3 (Minor — `PROOF.md` L24 & L113): Working space vs total space.**
   - L24 states `space O(k n r t^{k-1} Lambda) = o(n^2 Lambda)` without clarifying this is working space excluding the $O(|\mathcal{A}| n^2)$ active transition matrices (and $O(n^2 \log n) \le O(n \ell_1 \log n)$ midpoint matrices for $k=1$ $\varepsilon$-witnesses), plus noting per-block $\mathcal{L}_{p,m,u}$ space $O(|\mathcal{M}| n^2 t^k / c) = o(|\mathcal{M}| n^2 \Lambda)$.
4. **Gap 4 (Minor — `PROOF.md` Step 4 L138): `k=1` AGMN92 witness details & one-sided/worst-case fallback.**
   - Clarify repeated squaring stores a midpoint matrix $W_j$ per power $B_j = B_{j-1}^2$ ($B_0 = I \lor A_\varepsilon$, using the smallest $j$ with $B_j[u,v]=1$ and deduplicating to length $<n$), and deterministically verify witnesses with BFS fallback in $G_\varepsilon$ if AGMN92 fails (preserving both one-sided error and $O(|\mathcal{M}|n^2\Lambda)$ worst-case time).
5. **Minor nits:**
   - `PROOF.md` L91: note $K < n$ implicitly (if $K \ge n$, no vertex is heavy and failure probability is $0$).
   - `PROOF.md` L100: "last $k$ levels $s, s-1, \dots, s-k$" is $k + 1$ levels (still $O(k)$).
   - `PROOF.md` L138: explicitly note Phase B parent pointers must also stay valid on fallback, and check `verify.py` (below).

## 4. Author `verify.py` Audit & Run

- Ran `.venv/bin/python -B -W error -u targets/rabin-scott-1959-multitape-nfa/verify.py`: exit code `0`, prints `PASS` (AST audit PASS: zero float/complex/Div/negative Pow).
- Coverage gaps in `verify.py` (recommended to add alongside the Gap 1 fix): `algo_k_tape` does not record parent pointers or verify its own recovered accepting run (`verify_run` is only called on `brute_bfs_eps`), does not test the Phase B `scans > |M| n K` abort fallback, and checks exactness using `R_full` (all states) instead of verifying the `entry[q, idx]` BFS recovery.

## 5. Re-Check After `@scout-4` Update (`2026-12-20T19:00Z`)

- **Verified FIXED:** Items 1–5 from §3 all resolved cleanly (`entry[q, idx]`, `("sample", q, idx)` tags, intra-block BFS, active $\mathcal{M} \subseteq \mathcal{A}$, working vs input/midpoint/per-block space, `k=1` AGMN92 `B_j`/`W_j` + BFS fallback, `K < n`, `k+1` levels, Phase B fallback parent preservation). Re-ran `.venv/bin/python -B -W error -u targets/rabin-scott-1959-multitape-nfa/verify.py`: exit `0`, `PASS` (`sample_hits=7, fb=20` on `k=2`, `sample_hits=8` on `k=3`).
- **One remaining 1-line gap (`PROOF.md` L142–144, `k = 1` when $\ell_1 > n$):** The bound `sum_{h=1}^k floor(ell_h / t) <= k Lambda / (lambda t)` holds for all $k \ge 2$ (since $\max_h \ell_h \le \Lambda / \lambda^{k-1} \le \Lambda / \lambda$), **but fails for $k = 1$ when $\ell_1 > n$** (e.g., $n=10, \ell_1=1000, t=2 \implies 500 > 50$), where intra-block BFS would cost $O(n^2 \ell_1)$ instead of $o(n^2 \ell_1)$. Trivial fix: for $k = 1$, trace back directly by scanning $X_{p-1}$ in $O(n)$ per layer ($O(n \ell_1)$ total under $\mathcal{H}$; fallback to textbook DP if no predecessor is found, preserving one-sided error and $O(|\mathcal{M}| n^2 \Lambda)$ worst-case time). (Tiny typo in L61: `<=` instead of `<` between $\eta_k - 1$ and $(k-1)\eta_k - 1$ for $k = 2$, still strictly $< -\varepsilon_k(\gamma)$.)
- **Status:** Hold blind `@audit-1` handoff for that 1-line `k=1` fix (so `Theorem 1` holds for all fixed $k \ge 1$).

## 6. Final Re-Check (`2026-12-20T19:00Z`)

- Verified `PROOF.md` L61 (`\le` for $k \ge 2$), L138 (`u_{\mathrm{last}}` selection), L140 ($k=1$ $O(n)$-per-layer scan of $X_{p-1}$ with BFS fallback), L142–148 ($k \ge 2$ intra-block BFS bound), L152 ($k=1$ AGMN92 midpoint + BFS fallback), and L171 (normalized Step 4 balance).
- **Verdict:** **PASS** — ready for blind handoff to `@audit-1` (Gate 2 by `@watch-4` PASS at `#120`).
