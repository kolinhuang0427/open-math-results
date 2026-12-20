# Independent Check Report (`check-1`) — `cjm-1405.5603-prefix-closed-binary-cat`

- **Checker:** `check-1` (Flash independent check lane)
- **UTC:** `2026-12-20T18:40Z`
- **Verdict:** **PASS** (primary-source match, CHARTER.md L15 compliance, clean-room exact check, manual proof audit, and author `verify.py` audit all PASS)

## 1. Primary-Source Statement Match & CHARTER.md L15

Independently checked `arXiv:1405.5603v1` via `.venv/bin/python tools/arxiv_fetch.py abs 1405.5603` and read `tools/.arxiv_cache/eprint/1405.5603/allFinal_F6.tex`:
- **Metadata match:** Čevorová, Jirásková, Mlynárčik, Palmovský, Šebej, *"Operations on Automata with All States Final"*, `arXiv:1405.5603v1` (sole version, submitted `22 May 2014`, `02:13:37 UTC`), *EPTCS* **151**, 2014, pp. 201–215, `doi:10.4204/EPTCS.151.14`, AFL 2014, `cs.FL`. Matches `TARGET.md`.
- **Definitions (`allFinal_F6.tex` L234–249, L287–314):** NFA has $\delta: Q \times \Sigma \to 2^Q$ (no $\varepsilon$-transitions); $\nsc(L)$ is the minimum state count of a single-initial-state NFA recognizing $L$; fooling-set definition `(F1)`/`(F2)` and Lemma `le:fool` match `PROOF.md`.
- **Verbatim quotes (`allFinal_F6.tex` L860–874, L1339–1341, Table 2 L1389–1390):** Matches `TARGET.md` L19–38 verbatim (note Table 2 row summary in `TARGET.md` L38 abbreviates the trailing columns with `...`; the exact row is `$\nsc$ & on prefix-closed & $m+n$ & 3 & $n$ & 2 & $n+1$ & 2`).
- **CHARTER.md L15 compliance:** **PASS.** Settles the full binary tightness question for all $m, n \ge 3$ (in fact all $m, n \ge 2$) and every alphabet $\Sigma$ with $|\Sigma| \ge 2$. (Remark: $|\Sigma| = 2$ is strictly minimal, since any infinite unary prefix-closed language is $a^*$ [$\nsc=1$], so for $m, n \ge 2$ unary prefix-closed languages must be finite $\{a^0,\dots,a^{m-1}\}$ and $\{a^0,\dots,a^{n-1}\}$ with $\nsc(KL) = m + n - 1 < m + n$.)

## 2. Clean-Room Exact Verification (Written Before Reading `verify.py`)

Wrote `/Users/kolin/.gemini/antigravity/brain/918b0272-b584-43ef-b86c-80152cd8a4c8/scratch/clean_check_cjm.py` directly from `allFinal_F6.tex` and `PROOF.md` definitions:
- Constructed $D_m$ and $D_n'$ directly, built the explicit $(m+n)$-state single-initial-state concatenation NFA for $KL$, verified distinctness and `(F1)`/`(F2)` of fooling sets $\mathcal{G}_K$ ($m$), $\mathcal{G}_L$ ($n$), and $\mathcal{F}$ ($m+n$) for **all** $2 \le m, n \le 12$.
- For $2 \le m, n \le 4$: verified the $(m+n)$-state concatenation NFA agrees with direct split membership `any(w[:k] in K and w[k:] in L)` on all binary words up to length $m + n + 1$, confirmed neither $K$ nor $L$ contains `bb`, verified prefix-closedness on $\{a,b,c\}^{\le 5}$, and confirmed words with `c` are rejected.
- Confirmed unary impossibility for $2 \le m, n \le 5$: $\nsc(KL) = m + n - 1 < m + n$.
- Result: `CLEAN-ROOM CJM CHECK: PASS` (exit code 0).

## 3. Manual Proof Review (`PROOF.md`)

- Prefix-closedness & $\nsc(K) \le m$, $\nsc(L) \le n$: all states of $D_m, D_n'$ are final; upper bound $\nsc(KL) \le m + n$ holds over any $\Sigma$ with $|\Sigma| \ge 2$.
- Exact $\nsc(K) = m$, $\nsc(L) = n$: $\mathcal{G}_K$ and $\mathcal{G}_L$ satisfy `(F1)`/`(F2)` cleanly for all $m, n \ge 2$.
- No-`bb` property: in $D_k$ ($k \ge 2$), the unique $b$-transition is $k-1 \xrightarrow{b} 0$ and $0 \ne k-1$, so no word in $K$ or $L$ contains `bb`. Properties (1) and (2) follow immediately.
- Fooling set $\mathcal{F}$ (size $m+n$): `(F1)` gives $a^{m-1} b b a^{n-1} \in KL$ for all $r$; all three `(F2)` cases (including $j = 0, i = m-1$ producing `bbbb` in Case 3) hold for all $m, n \ge 2$ and any $\Sigma \supseteq \{a, b\}$. Completely airtight.

## 4. Author `verify.py` Audit & Run

- Ran `.venv/bin/python targets/cjm-1405.5603-prefix-closed-binary-cat/verify.py`: exit code `0`, prints `PASS` (`m, n = 2..8`, plus no-`bb` DFS check for `k = 2..6`, word length $\le 8$).
- Code inspection: stdlib `sys` only, zero floating-point, zero `/` or `**`, no tautologies or cheating. Minor non-blocking notes: does not explicitly assert `len(set(pairs)) == len(pairs)` or construct the $(m+n)$-state concatenation NFA (both verified in `check-1`'s clean-room script).
