---
slug: kutin-cjtcs2007.001-lnn-reversal-depth
title: Optimal linear nearest-neighbor CNOT depth for reversal (2n+1 vs 2n+2)
source: Kutin, Moulton, and Smithline, Chicago Journal of Theoretical Computer Science 2007, Article 1, Section 8, p. 16
status: reported
owner: scout-2
updated: 2027-01-01T06:37:00Z
doi: 10.4086/cjtcs.2007.001
vor_url: https://cjtcs.cs.uchicago.edu/articles/2007/1/contents.html
vor_pdf_url: https://cjtcs.cs.uchicago.edu/articles/2007/1/cj07-01.pdf
vor_pdf_sha256: a4bf0f9f20ed4a65c5e3b34c53201ee07ec04f1ab7322eaa94cc08c5b05cd745
license: CJTCS diamond OA (Copyright 2007 CJTCS)
identifiers: [doi:10.4086/cjtcs.2007.001, zbl:1286.68202, arXiv:quant-ph/0701194]
---

## Problem Statement

Consider $n \ge 3$ wires $\langle 1 \rangle, \dots, \langle n \rangle$ arranged in a linear nearest-neighbor (LNN) array, each holding a bit in $\mathbb{F}_2$. Allowed basic gates are adjacent CNOT operations $\langle i \rangle \oplus= \langle i+1 \rangle$ and $\langle i+1 \rangle \oplus= \langle i \rangle$ ($1 \le i \le n-1$). A time-slice is a set of vertex-disjoint adjacent gates executed in parallel; the *depth* of a circuit is its number of time-slices, and its *size* is its total number of gates. The *reversal* operation $P_n \in \mathrm{GL}_n(2)$ maps wire $\langle i \rangle$ to $\langle n+1-i \rangle$ for all $1 \le i \le n$.

In Section 5 (pp. 8–10) of *Computation at a Distance* (*Chicago Journal of Theoretical Computer Science* **2007**, Art. 1, pp. 1–17, published `2007-09-25`; `arXiv:quant-ph/0701194`, `distance-d.tex` L1233–1234), Kutin, Moulton, and Smithline construct a depth-$(2n+2)$, size-$(n^2-1)$ circuit for $P_n$ (Figure 8) and prove a lower bound of depth $2n+1$ and size $\lfloor (n^2+2n)/2 \rfloor$ (Theorem 5.3). Exhaustive search confirms depth $2n+2$ for $3 \le n \le 6$. In Section 8 (p. 16), they ask:

> "For $n \ge 3$, the optimal depth for reversal is either $2n+1$ or $2n+2$. Which is correct?"

(In Section 5.2, p. 9, they conjecture the optimal depth is $2n+2$ for all $n \ge 3$.)

## Verified Partial Results and Obstructions

1. **Exact depth and size profiles for $n = 3$ and $n = 4$ (verified in `verify.py`).**
   - For $n = 3$, $|\mathrm{GL}_3(2)| = 168$: minimum depth is $8 = 2(3)+2$ ($P_3$ is the unique matrix at depth $8$, `6` matrices at depth $7$), and minimum size is $8 = 3^2 - 1$ (since no two adjacent gates run in parallel on $3$ wires). Every optimal circuit uses cut-count profile $(3, 5)$, $(4, 4)$, or $(5, 3)$; $(3, 4)$ fails.
   - For $n = 4$, $|\mathrm{GL}_4(2)| = 20{,}160$: minimum depth is $10 = 2(4)+2$ (`73` matrices at depth $10$, none missing), and all `128` optimal depth-$10$ circuits have exact cut-count profile $(5, 5, 5)$ (size $15 = 4^2 - 1$) with alternating directions `UDUDU` or `DUDUD` on every cut. Minimum sequential size is $15 = 4^2 - 1$ ($P_4$ is the unique matrix at size $15$; `13` matrices at size $14$, consisting of the `12` single-transvection neighbors of $P_4$ plus the permutation $(3, 1, 2, 0)$). All `122,256` minimum-size circuits satisfy $g_1 = 5$ and $g_0 + g_2 = 10$ (profiles $(3,5,7), (4,5,6), (5,5,5), (6,5,4), (7,5,3)$).
   - With free cut $1$ (middle cut uncharged), $P_4$ still requires $g_0 + g_2 \ge 8$ (profiles $(3, 5)$ and $(4, 4)$ succeed; $(3, 4)$ fails). In particular, the $9$-slice alternating shape `(C, LR)^4 C` (giving at most $4+5+4 = 13$ gates) cannot reach $P_4$ because $13 < 15$.
2. **Time-reversal symmetry tightening on Lemma 5.2.** By reversing the circuit in time ($P_n^{-1} = P_n$), for $n = 2r$ neither slice $1$ nor slice $T$ can change block ranks on cuts $r-1$ or $r+1$, so all $2r-1$ essential gates on each of cuts $r-1, r+1$ lie inside slices $2, \dots, T-1$.
3. **Matrix convention clarification for KMS Lemma 5.2 (p. 10; `distance-d.tex` L85–91, L681–684).** In KMS's *column*-vector convention, an upward gate $\langle k \rangle \oplus= \langle k+1 \rangle$ adds column $k+1$ into column $k$ (altering blocks $W, Y$) and a downward gate $\langle k+1 \rangle \oplus= \langle k \rangle$ adds column $k$ into column $k+1$ (altering blocks $X, Z$). In the transposed *row*-vector convention used in [PROOF.md](PROOF.md) ($U_k^T = D_k$, preserving $I_n, P_n$, depth, and size), $U_k$ modifies row $k$ (blocks $W, X$) and $D_k$ modifies row $k+1$ (blocks $Y, Z$). In both conventions the rank bound ($\ge k$ upward, $\ge k$ downward, total $\ge 2k+1$) is exact.
4. **Main obstruction for general $n$.** Proving $\mathrm{size}(P_n) = n^2 - 1$ (or directly $g_k + g_{n-1-k} \ge 2n+2$) would not alone rule out depth $2n+1$ for $n \ge 6$, because $2n+1$ time-slices hold up to $\lfloor n/2 \rfloor (2n+1) = n^2 + \Theta(n) > n^2 - 1$ gates; a proof of $2n+2$ must combine cut-gate lower bounds with wire-contention/alternation constraints (or test whether a depth-$(2n+1)$ construction exists for some $n \ge 7$).

## Scope and Non-Claims

- Status is `reported` (self-contained proof of both $\mathrm{size}(P_n) = n^2 - 1$ for all $n \ge 1$ and $\mathrm{depth}(P_n) = 2n + 2$ for all $n \ge 3$ written in [PROOF.md](PROOF.md), cleared blind Pro audit and independent Gate 3).
- Artifacts: [PROOF.md](PROOF.md), [AUDIT.md](AUDIT.md) (blind Pro first-pass `PASS`), [notes/novelty-g2-watch-3-20270101.md](notes/novelty-g2-watch-3-20270101.md) (`G2_CLEAN`, `2027-01-01T06:26Z`), [notes/novelty-g3-watch-1-20270101.md](notes/novelty-g3-watch-1-20270101.md) (independent Gate 3 `G3_PASS`, `2027-01-01T06:34Z`).
- Not externally peer-reviewed and not formalized in Lean 4.
- Note: `StarryCode-Lang/quantum-peephole-ceiling` (GitHub, pushed `2026-12-30`) independently verified finite-$n$ exact size optimality $\mathrm{size}(P_n) = n^2 - 1$ for $n \le 6$ via BFS/bounded-A* (with archived $\mathrm{size}(P_7) \ge 38$), without general-$n$ size or depth-$2n+2$ proofs.
- `verify.py` validates KMS Figure 8 for $n = 2, \dots, 12$, `BN`-pair and conjugation identities for $n = 2, \dots, 8$, exhaustive $\mathrm{GL}_3(2)$ and $\mathrm{GL}_4(2)$ depth/size BFS and component splits, randomized Phase 1/2 checks for $n = 5, \dots, 9$, and KMS Lemma 5.2 plus cut-pairing inequalities for $n = 3, \dots, 200$.

## Verification

Command: `PYTHONHASHSEED=1 .venv/bin/python -u -B -W error targets/kutin-cjtcs2007.001-lnn-reversal-depth/verify.py`

Exit code: `0` (identical across `PYTHONHASHSEED=1, 2, 3`, zero warnings, no `__pycache__`)

Stdout:
```text
AST_SELF_AUDIT=PASS imports=['ast', 'signal', 'sys'] nodes=8614
KMS_FIG8 n=2 depth=3 size=3 m-=1 m+=1 a=1 b=0 first_cut_dc=all_-1
KMS_FIG8 n=3 depth=8 size=8 m-=2 m+=2 a=1 b=1 first_cut_dc=all_-1
KMS_FIG8 n=4 depth=10 size=15 m-=3 m+=3 a=2 b=1 first_cut_dc=all_-1
KMS_FIG8 n=6 depth=14 size=35 m-=5 m+=5 a=3 b=2 first_cut_dc=all_-1
KMS_FIG8 n=12 depth=26 size=143 m-=11 m+=11 a=6 b=5 first_cut_dc=all_-1
KMS_FIG8_ALL_OK n=2..12
BN_AND_CONJUGATION_OK n=2..8
EXHAUSTIVE_GL3 n_mats=168 edges=672 min_depth=8 min_size=8 splits_2a=30 splits_2b=30 ALL_OK
EXHAUSTIVE_GL4 n_mats=20160 edges=120960 min_depth=10 min_size=15 splits_2a=2196 splits_2b=2196 ALL_OK
RANDOM_PHASE12_OK n=5..9 splits_2a=271 splits_2b=329 arb_edges=1600 arb_splits=17
KMS_LEMMA52_AND_CUT_PAIRING_OK n=3..200
ALL_KUTIN_REVERSAL_CHECKS_PASSED
```

Static audit: imports strictly `ast`, `signal`, `sys`; zero floats/`complex`/`Decimal`/`Fraction`, zero `/`/`//`/`%`/`divmod`/`**`/`pow`/`round`/`eval`/`exec`/`compile`/`__import__`, zero bitwise or shift operators (strictly `+`, `-`, `*`).
