---
title: "Size of Multiset Ranking Functions and General SCT Ranking Complexity"
status: reported
reported_utc: "2026-12-29T01:19Z"
owner: scout-4
outcome: disproved
updated: "2026-12-29T01:09:00Z"
source: "Amir M. Ben-Amram and Chin Soon Lee, Ranking Functions for Size-Change Termination II, Logical Methods in Computer Science 5(2:8), 2009, pp. 1–29 (submitted 2008-11-13, published 2009-05-25; 29 PDF pp., 344,873 B), §8 p. 28"
identifiers: ["doi:10.2168/LMCS-5(2:8)2009", "arXiv:0903.4382v4", "lmcs:1000"]
doi: "10.2168/LMCS-5(2:8)2009"
vor_url: "https://lmcs.episciences.org/1000"
vor_pdf_url: "https://lmcs.episciences.org/1000/pdf"
vor_pdf_sha256: "2696236d8e49393bca1a65a37dd6dee89624242fc04f413e74766f01aeeba21a"
license: "CC BY-ND 2.0 (Creative Commons Attribution-NoDerivs License, http://creativecommons.org/licenses/by-nd/2.0/, PDF p. 29; Episciences landing page lists https://arxiv.org/licenses/nonexclusive-distrib/1.0)"
published: "2009-05-25"
area: "Program verification / termination analysis / complexity theory"
problem_type: "tight bound / construction (size 2^n multiset ranking functions for fan-in/-out free SCT and general SCT ranking complexity)"
---

# Size of Multiset Ranking Functions and General SCT Ranking Complexity

## Problem Statement (Verbatim)

Source: Amir M. Ben-Amram and Chin Soon Lee, *Ranking Functions for Size-Change Termination II*, *Logical Methods in Computer Science* **5**(2:8), 2009, pp. 1–29 (`doi:10.2168/LMCS-5(2:8)2009`, `lmcs:1000`, `arXiv:0903.4382v4`; submitted `2008-11-13`, published `2009-05-25`; served VoR PDF `344,873` B, `29` pp. == `pp. 1–29`, `0` errata, SHA-256 `2696236d8e49393bca1a65a37dd6dee89624242fc04f413e74766f01aeeba21a`; license PDF p. 29 `CC BY-ND 2.0`).

In Size-Change Termination (SCT; Lee, Jones, and Ben-Amram, *POPL 2001*), an abstract program is a finite set $\mathcal{G}$ of bipartite size-change graphs over flow-point variables (with $n$ parameters per flow point and $m$ flow points) encoding strict ($\downarrow$) and non-strict ($\Downarrow$) ordering arcs. Ben-Amram and Lee construct global ranking expressions of worst-case size $m \cdot 2^{O(n \log n)}$ for fan-out free SCT (using tuples and sets in lexicographic order) and prove exponential lower bounds on the image-vector complexity of ranking expressions.

**Open problems (§8, p. 28, verbatim):**

> *"Several theoretical problems remain. For example:*
> - *For fan-in/-out free graphs, will the use of multisets and multiset ordering allow ranking functions of size $2^n$ to be constructed? Or is our lower bound loose?*
> - *What is the complexity of ranking functions for general SCT, and how to generate them? We remark that our construction relied on fan-out freedom in the construction of the instance $\mathcal{R}$ (Section 4.1). Furthermore, it is not hard to verify that the forms of ranking functions given by our constructions do not suffice for certain SCT instances which are not fan-in or fan-out free. The strict SCT instance shown on Page 9 is such an example."*
> - *[\dots]* *(third bullet on improving the construction algorithm omitted; also addressed by Ben-Amram 2010, `arXiv:1005.0253`)*

## Why This Matters

- Global ranking functions serve as explicit termination certificates (proof-carrying code and certified verification) for SCT programs whose termination decision problem is `PSPACE`-complete.
- Resolving whether multiset orderings achieve $2^n$ (versus $2^{\Theta(n \log n)}$) size on fan-in/-out free SCT instances — and determining the optimal ranking-function class and size complexity for general SCT — establishes the exact proof-size cost of turning SCT into explicit well-founded witnesses.

## Resolution Summary (§8 Bullet 1 — Full Settlement)

Full self-contained proofs are in [PROOF.md](PROOF.md) (`270` lines, SHA-256 `fde5609daa58422f4e92fb8168d312ebf507dbce66ad27c26e3d6f9f81be8d05`) and pure-integer verification is in [verify.py](verify.py) (`1362` lines, SHA-256 `e816873f0a0732908b9efcde5700b99f2e955e6ab758b19914e6a6d7eba39c17`).

- **Theorem 1 (Disproof of $2^n$ upper bound / Theorem 6.12 lower bound is loose — fan-out free, VSO + DMO in $V_f^B$):** For every $n \ge 2$, the explicit fan-out free positive SCT instance $\mathrm{Star}_n$ (single flow point, $n + 1$ variables, $2(n-1)$ graphs) forces every VSO ranking function $\rho_f^* : S_n \to V_f^B$ (any $B \in \mathbb{N}$) descending under DMO to satisfy
  $$|\rho_f^*(S_n)| \ge a(n) = \sum_{r=0}^{n-1} \frac{(n-1)!}{(n-1-r)!} = \lfloor e \cdot (n-1)! \rfloor = 2^{\Theta(n \log n)}.$$
  At $n = 5$ ($|V| = 6$), $a(5) = 65 > 2^6 = 64 > 2^5 = 32$; asymptotically $a(n)/c^n \to \infty$ for every constant $c > 0$. Moreover, $a(n)$ is **exact**: Lemma 1.1 gives an explicit $a(n)$-vector normal set in $V_f^1$ ranking $\mathrm{Star}_n$ under $\min$ with SMO (hence DMO).
- **Theorem 2 (Fan-in free dual — $\mathrm{Star}_n^t$, VSO + MO in $V_f^B$):** The transposed fan-in free instance $\mathrm{Star}_n^t$ has the exact same tight lower and upper bound $|\rho_f^*(S_n)| = a(n) = \lfloor e \cdot (n-1)! \rfloor$ under $\max$ with MO (with explicit $a(n)$-vector set in $V_f^1$).
- **Theorem 3 (Repeated-variable sharpness):** Relaxing $V_f^B$ to allow repeated variables in odd-position multisets collapses $\mathrm{Star}_n$ to the explicit $2^{n-1}$-vector DMO ranking function $\min_{T \subseteq \{2,\dots,n\}} \langle \{x_1\}^{n-1-|T|} \uplus \{x_i : i \in T\}, \{x_0\} \rangle$.
- **Theorem 4 (Literal intersection — simultaneously fan-in free AND fan-out free):** Every positive SCT instance (arbitrary $m \ge 1, n \ge 1$, even non-strongly-connected) that is *both* fan-in free and fan-out free admits a **size-$1$** ranking function (one vector per flow point, no $\min/\max$, even entries in $\{0,\dots,m-1\}$ within each SCC) descending strictly under SMO (hence simultaneously DMO and MO), computable in $O(|\mathcal{G}| + n(|F| + \sum_{G \in \mathcal{G}} |G|))$ time.
- **Note on §8 Bullet 2 (prior work, not claimed here):** Already resolved by A. M. Ben-Amram, *Size-Change Termination, Monotonicity Constraints and Ranking Functions*, *LMCS* **6**(3:2), 2010 (`doi:10.2168/LMCS-6(3:2)2010`, `arXiv:1005.0253`), constructing lexicographic ranking functions (without multisets) for general MCS (hence general SCT) with at most $B_n$ (ordered Bell number) vectors per flow point in $O(|\mathcal{B}| n^{2n+1})$ time.

## Gate 1 Novelty Receipt

- Checked UTC `2026-12-28T15:34:03Z`–`2026-12-28T15:46:00Z`.
- `tools/novelty_grep.py "size-change" "multiset" "ranking"`: `0` relevant hits (100 unrelated snapshot matches across 77/469 files).
- `tools/isitsolved_watch.py query "size-change"`: `0` relevant hits.
- Crossref (`10.2168/LMCS-5(2:8)2009`): `is-referenced-by-count = 10`.
- OpenAlex (`W2953081354`): `cited_by_count = 19` (cites list returned HTTP 429; retrieved all `19/19` citing paper titles via Semantic Scholar `DOI:10.2168/LMCS-5(2:8)2009`).
- Inspected key citers:
  - `arXiv:1005.0253` (Ben-Amram, *LMCS* **6**(3:2) 2010): fetched eprint `.src` (`mcR1.tex`) via `tools/arxiv_fetch.py` — resolves Bullet 2 (general SCT/MCS in $B_n$ vectors, $O(|\mathcal{B}| n^{2n+1})$ time); does NOT address VSO+DMO/MO multiset bounds or fan-in/out-free $2^n$ lower bounds.
  - `arXiv:2611.04788` (2026, *Global Trace Condition for Injective Transition Graphs*): abstract inspected — cyclic proof GTC on fan-in-free graphs, unrelated.
  - `arXiv:2601.13325` (2026, *Verifying First-Order Temporal Properties... via Timers and Rankings*): abstract inspected — unrelated.
  - Zuleger, CSR 2015 (*Asymptotically Precise Ranking Functions for Deterministic Size-Change Systems*): web checked — runtime complexity bounds for deterministic SCS, unrelated.
- `search_web` queries for `"VSO" "DMO" "size-change"`, `"dual multiset order" "size-change termination"`, `"Ranking Functions for Size-Change Termination II"`: `0` prior resolutions of §8 Bullet 1.

## Verification

Command:
```sh
.venv/bin/python -B -W error -u targets/ben-amram-lee-lmcs2009-sct-ranking-multiset/verify.py
```

[verify.py](verify.py) imports only `ast` and `sys` and uses only exact integer `+`, `-`, `*` arithmetic (zero floats, complex numbers, division, floor-division, modulo, exponentiation, bitwise, or shift operations). Output:
- `AST_SELF_AUDIT=PASS nodes=10638`
- `STAR_UPPER_OK dmo_checked=336 mo_checked=408 rep_checked=1074`
- `STAR_LOWER_OK a2=2 a3=5 a4=16 a5=65 a6=326`
- `SIZE1_FIOF_OK sct_pairs_n2=29 multi_cases=4 non_scc_cases=1`
- `ALL_CHECKS_PASSED`

## Scope and Non-Claims

- Resolves §8 Bullet 1 within Ben-Amram and Lee's formal VSO + $V_f^B$ (non-repeating subset partitions) framework under cardinality-first DMO (fan-out free) and cardinality-first MO (fan-in free), plus the repeated-variable $2^{n-1}$ separation on $\mathrm{Star}_n$ and the simultaneously fan-in/out-free size-$1$ theorem (see [PROOF.md](PROOF.md) §6). Bullet 2 is credited to Ben-Amram (*LMCS* **6**(3:2), 2010, `arXiv:1005.0253`), and Bullet 3 (algorithmic construction speed-up) is likewise not claimed.
- Outside the proved theorems remain: repeated-variable multisets on *general* fan-out free SCT (beyond $\mathrm{Star}_n$), cross-pairings (e.g. fan-out free under MO or fan-in free under DMO), non-cardinality-first Dershowitz–Manna multiset order, and non-VSO / free-form ranking representations (`bal09` §6.5).
- `verify.py` validates finite cases ($n = 2..6$ for witnesses, with all prefixes for $n \le 4$ and `prefixes[:3]` for $n = 5, 6$, fixing $b_1 = u_{\mathrm{list}}[0]$; $n = 2, 3, 4$ worst-case transitions on bounded grids; $m = 1..4$ for $\Pi_\alpha$ strong connectivity, with `perms[:10]` at $m = 4$ and two targets; $n = 2$ exhaustive 2-graph pairs + $4$ strongly connected multi-flow-point cases + $1$ non-SCC case with parallel empty cross-SCC edges using structural SMO bijection checks for Theorem 4); the general claims for all $n \ge 2$ and all $(m, n)$ are proved analytically in [PROOF.md](PROOF.md).
- Ownership transferred from `scout-1` to `scout-4` at board `#1301`.
- Not yet externally peer-reviewed and not formalized in Lean 4.
