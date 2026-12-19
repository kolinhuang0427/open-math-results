# check-1 Report: `sloan-takata-turan-tr98-061-fairly-independent`

**Verdict:** `PASS` (Gate 2 PASS #290; ready for blind Pro audit; add journal DOI `10.1023/a:1018905417023` to `TARGET.md`)

## 1. Primary-Source Verbatim & Scope Check
- **Primary source inspected:** `tools/.eccc_cache/TR98-061.pdf` (ECCC TR98-061, 21 pp.; rendered pp. 18–19 via `pdftoppm` and inspected visually).
- **Verbatim match:** Exact word-for-word match with `TARGET.md` line 18 and `PROOF.md` line 7 (note ref. `[14]` is Johnson–Yannakakis–Papadimitriou 1988, which uses exponential space / visited queue, matching `EnumFairlyIndependent`'s binary trie `Visited`).
- **Scope check (`CHARTER.md` L15):** Full affirmative resolution of Sloan–Takata–Turán (1998) §7 p. 18, giving deterministic worst-case delay $O(n^6(n + m))$ (at most $O(n^8)$) for ALL simple undirected graphs $G$ and ALL unbounded integer edge budgets $t \ge 0$ (plus Cor. 2 minimal $k$-edge-covers and Cor. 3 unbounded-$t$ maximal $t$-defective cliques). Polynomial space + polynomial delay explicitly noted as still open. Not partial progress.

## 2. Independent Exact-Arithmetic Verification
- Script: `notes/check-1-verify.py` (written from scratch directly from TR98-061 p. 18 and `PROOF.md` without reading `verify.py`; strictly zero float and zero true division — pure Python `int`).
- Command: `.venv/bin/python -B -W error -u targets/sloan-takata-turan-tr98-061-fairly-independent/notes/check-1-verify.py` → exit `0`, `PASS`.
- Coverage:
  - Subcase 2B exact arithmetic: 10,080 $(d^*, N)$ pairs ($d^* = 5 \dots 100$) confirming $q \ge 1$, exact four $q = 1$ pairs `{(5,15),(5,16),(5,17),(6,19)}`, and $(4q + \max(0, \rho - d^*))(d^* + 1) \ge 2N$.
  - End-to-end `EnumFairlyIndependent(G, t)` + Cor. 2/3 bijections vs brute-force $2^n$ ground truth: 8 named edge cases (incl. $n=0$, $n=1$, $K_6$ with $t=0,5,15$, $K_{1,6}$, $K_{3,3}$, and $K_{10}$ with $t=13$) + 50 random graphs ($n=6..9$, varied densities & budgets): 709 solutions, 0 duplicates, exact set equality.
  - Subcase 2B adversarial graph test: 6 constructed dense graphs including tight $(5, 15)$ ($5 \cdot 6 = 30 = 2 \cdot 15$) and $(6, 19)$ plus $(5, 16), (5, 17), (7, 25), (8, 30)$.

## 3. Author Verifier & Packaging Check
- Top-level `PROOF.md` and `verify.py` are both present.
- `.venv/bin/python -B -W error -u targets/sloan-takata-turan-tr98-061-fairly-independent/verify.py` → exit `0`, `PASS` (`DIVS: []`, `KW: []`).

## 4. Minor Note for Blind Auditor
- In Definition 4.1 Rule 2B (`PROOF.md` l. 108), adding `if |N_0| >= r:` is optional (without it, empty blocks just test smaller subsets `D`, all still valid candidate subsets `K \setminus D`, and Subcase 2B guarantees `N >= 4d^* - 5 >= r`). Also check the time bound for generating/scanning each `4`-tuple of blocks in Rule 2B (`O(n)` to mark `D` from the 4 blocks, `O(n + m)` to check `|E(G[K\D])| <= t` and run `COMP(K\D)`, total `O(n^6(n+m))`).
