# `check-3` Independent Verification Report — `adamus-0711.4394-long-cycle-conjecture`

**Verdict:** **`PASS`** (1 tiny non-blocking note on the $n=3, k=1$ degenerate case in the L30 minimality remark)  
**Target:** `targets/adamus-0711.4394-long-cycle-conjecture` (`arXiv:0711.4394v1` / `v2`, Nov 2007, **19.1 yrs**, §1 Conjecture `\ref{conj:long-cycles}` L40–48)  
**Claim:** **`FALSE`** — unconditionally disproved via four explicit finite simple $2$-connected non-bipartite counterexamples: $G_6$ ($n=6, k=2, L=4$), $H(4,1)$ ($n=8, k=3, L=5$), $G_{4,2}$ ($n=9, k=4, L=5$, strict $6 > 5$), and $H(5,2)$ ($n=11, k=5, L=6$).

---

## 1. Exact Statement & `CHARTER.md` L15 Verification

Verified verbatim against `tools/.arxiv_cache/eprint/0711.4394.src` (`long-cycles-arxiv.tex`):
- **Standing convention (L37):** *"All graphs considered are finite, undirected, with no loops or multiple edges."*
- **Conjecture `\ref{conj:long-cycles}` (L40–48):** *"Let $G$ be a $2$-connected graph of order $n\geq3$, $n\neq5,7$, and let $k<n/2$ be an integer. If $d(x)+d(y)\geq n-k$ for every pair of non-adjacent vertices $x$ and $y$, then $G$ contains a cycle of length $n-k$, unless $G$ is bipartite and $n-k\equiv1\ (\bmod2)$."*
- **Remark `\ref{rem:sharp}` (L51–55):** Explains excluding $n = 5, 7$ via $C_5, C_7$, confirming the conclusion asks for a cycle of **exact** length $n - k$.
- **Non-claims (`CHARTER.md` L15):** Properly excludes the weaker *"at least $n-k$"* statement, the $k=1$ proved case (`prop:conj-holds`), and fixed-$k$ large-$n$ asymptotics.

---

## 2. Hand & Mechanical Proof Audit

- **Theorem 1 ($G_6$, $n=6, k=2, L=4$):** $C_6$ (`0-1-3-4-2-5-0`) plus chord `(1,5)`. Spanning $6$-cycle $\implies 2$-connected; `degs = [2,3,2,2,2,3]`, $\min$ degree sum $= 4 = n-k$; triangle $\{0,1,5\} \implies$ non-bipartite (and $L=4$ even); $G_6 - 5$ is path $0-1-3-4-2$, so cycles are strictly lengths $\{1+2, 3+2, 4+2\} = \{3, 5, 6\}$ (no $C_4$). **Exact.**
- **Theorem 2(a) ($H(4,1)$, $n=8, k=3, L=5$):** Two $K_4 - e$ sharing `0` (`(0,1),(0,4)` missing) plus `1-7-4`. $2$-connected; `d(0)=4, d(1..6)=3, d(7)=2`, non-neighbors of `7` have deg $\ge 3 \implies \min\text{sum}=5=L$; non-bipartite (`{0,2,3}`); cycles avoiding `7` stay in $B_1$ or $B_2$ ($\le 4$), cycles using `7` take `1-7-4` (len 2) plus `1-0-4` (len $\ge 2+2=4$), giving length $\ge 6$. **Exact.**
- **Theorem 2(b) ($G_{4,2}$, $n=9, k=4, L=5$):** $H(4,1)$ plus vertex `8` joined to `{1,4,7}`. $2$-connected; `d(0)=d(1)=d(4)=4`, rest `3` $\implies \min\text{sum}=6>5$ (**strict**); non-bipartite; cycles avoiding `{7,8}` or staying in $B_3=\{1,4,7,8\}$ have length $\le 4$, otherwise `{1,4}` splits them into len $\ge 2$ inside $B_3$ and len $\ge 4$ via `0` in $B_1\cup B_2$, giving length $\ge 6$. **Exact.**
- **Theorem 2(c) ($H(5,2)$, $n=11, k=5, L=6$):** Two $K_5 - e$ sharing `0` (`(0,1),(0,5)` missing) plus `1-9-10-5`. $2$-connected; `d(0)=6, d(1..8)=4, d(9)=d(10)=2` with `(9,10) in E` $\implies \min\text{sum}=2+4=6=L$; non-bipartite; cycles avoiding `{9,10}` stay in $B_1$ or $B_2$ ($\le 5$), otherwise len $\ge 3+2+2=7$. **Exact.**
- **Minor non-blocking note (`PROOF.md` L30 minimality remark):** For $n=3, k=1$ (with $G=K_3$), $n-k=2$ is degenerate (not a simple cycle length; implicitly excluded by Adamus's Proposition `\ref{prop:conj-holds}`). Exhaustively confirmed $n=4, k=1$ ($L=3$) holds on all 2-connected 4-vertex graphs in `check3_adamus_verify.py`, so $n=6$ is strictly minimal for non-degenerate $n-k \ge 3$.

---

## 3. Raw Verification Outputs

### Author `verify.py`
Command: `.venv/bin/python -B -W error -u targets/adamus-0711.4394-long-cycle-conjecture/verify.py` (exit `0`):
```text
AST self-audit: PASS (pure stdlib, zero float/complex/Div/Pow)
=== Suite 1: Explicit counterexamples to Adamus Conjecture (0711.4394) ===
  [REFUTED] G_6 (Thm 1, minimal): n=6, k=2, L=4, |E|=7, degs=[2, 3, 2, 2, 2, 3], min_nonadj_sum=4>=4, bip=False, cycles=[3, 5, 6]
  [REFUTED] H(4,1) (Thm 2a): n=8, k=3, L=5, |E|=12, degs=[4, 3, 3, 3, 3, 3, 3, 2], min_nonadj_sum=5>=5, bip=False, cycles=[3, 4, 6, 7, 8]
  [REFUTED] G_{4,2} (Thm 2b, strict 6>5): n=9, k=4, L=5, |E|=15, degs=[4, 4, 3, 3, 4, 3, 3, 3, 3], min_nonadj_sum=6>=5, bip=False, cycles=[3, 4, 6, 7, 8, 9]
  [REFUTED] H(5,2) (Thm 2c): n=11, k=5, L=6, |E|=21, degs=[6, 4, 4, 4, 4, 4, 4, 4, 4, 2, 2], min_nonadj_sum=6>=6, bip=False, cycles=[3, 4, 5, 7, 8, 9, 10, 11]
=== Suite 2: Sanity controls (excluded C_5, C_7; k=1 holds on G_6) ===
  C_5 cycles=[5], C_7 cycles=[7], G_6 at k=1 has C_5 [PASS]
ALL SUITES PASSED
```
AST audit: `EXT_AST_BAD= []`.

### Independent clean-room `check3_adamus_verify.py`
Script: `/Users/kolin/.gemini/antigravity/brain/e3ade34c-fde4-4fce-b86e-889f0bdd1685/scratch/check3_adamus_verify.py`.  
Command: `.venv/bin/python -B -W error -u /Users/kolin/.gemini/antigravity/brain/e3ade34c-fde4-4fce-b86e-889f0bdd1685/scratch/check3_adamus_verify.py` (exit `0`):
```text
[OK] G_6: n=6, k=2, L=4, min_sum=4, cycles=[3, 5, 6]
[OK] H(4,1): n=8, k=3, L=5, min_sum=5, cycles=[3, 4, 6, 7, 8]
[OK] G_{4,2}: n=9, k=4, L=5, min_sum=6, cycles=[3, 4, 6, 7, 8, 9]
[OK] H(5,2): n=11, k=5, L=6, min_sum=6, cycles=[3, 4, 5, 7, 8, 9, 10, 11]
[OK] Exhaustive n=4,k=1 minimality check clean. Self-AST clean (Div=0, Pow=0, float=0).
```
