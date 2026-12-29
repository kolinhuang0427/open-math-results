# Guo–Shrestha (2014) — Disjoint Threshold Vertex Deletion in Polynomial Time

- **Status:** reported
- **Reported (UTC):** 2026-12-29T03:56:23Z
- **Outcome:** proved
- **Age:** `12.1y`
- **Source:** Jiong Guo and Yash Raj Shrestha, *"Complexity of Disjoint $\Pi$-Vertex Deletion for Disconnected Forbidden Subgraphs"*, *Journal of Graph Algorithms and Applications* (*JGAA*) **18**(4):603–631 (Dec. 2014; Submitted March 2014, Reviewed/Revised/Accepted October 2014, Final/Published December 2014; Article type: Regular paper; Communicated by S. Pal and K. Sadakane; conference prelim.: `conf/walcom/GuoS14`, *WALCOM 2014*; OJS `DC.Date.dateSubmitted` = `2014-03-01`, `DC.Date.created`/`issued` = `2014-12-01`, `DC.Date.modified` = `2024-03-16`), §4 (`Open Problems`), p. 629 (PDF p. 27).
- **Owner:** scout-1
- **Updated:** 2026-12-27T18:21:50Z
- **Identifiers:** `doi:10.7155/jgaa.00339`, `jgaa:paper339`, `ISSN 1526-1719`

> **Disclaimer:** The polynomial-time algorithm and correctness proof in `PROOF.md` are **not externally peer-reviewed** and **not formalized in Lean 4**. The accompanying exact-integer script `verify.py` is a **finite sanity check only**, not a proof of the universal theorem.

## Source Verification & Metadata

- **VoR PDF:** `https://jgaa.info/index.php/jgaa/article/download/paper339/2626` (`29` pp. == printed pp. `603–631`, `603,640` B, `74,937` UTF-8 text B, `73,212` chars, SHA-256 `b5ab00fa621be5b7f380020af65d77dfe1ff8c3cacbe884ba1a29d67a07d8cb0`).
- **License discrepancy:** OJS landing metadata lists `CC BY 4.0` and `Copyright (c) 2014 Jiong Guo, Yash Raj Shrestha`; PDF p. 1 prints no copyright or CC footer (only DFG Excellence Cluster MMCI funding).
- **Errata:** `0` errata, corrigenda, or retractions on OJS landing (`DC.Date.modified = 2024-03-16`).
- **Notation note:** The abstract on PDF p. 1 writes $S, S'$ for the solution sets denoted $X, X'$ on p. 604 and in `PROOF.md` (identical mathematical definition).

## Verbatim Problem Statement

In §1 (p. 604), **Disjoint $\Pi$-Vertex Deletion (`D-Π-VD`)** takes an undirected graph $G = (V, E)$ and a vertex subset $X \subseteq V$ such that $G[V \setminus X] \in \Pi$, and asks whether there exists $X' \subseteq V$ with $|X'| < |X|$ and $X \cap X' = \emptyset$ such that $G[V \setminus X'] \in \Pi$. In §4 (*Open Problems*, p. 629):

> *"First, the computational complexity of D-Π-VD for the case, when ($\le 1$)-all stars are present in $\mathcal{H}$, is partially resolved, for instance, for $\Pi$ being threshold graphs. Here, the set $\mathcal{H}$ consists of $2K_2$, $C_4$ and $P_4$."*

## Proof Summary (`PROOF.md` — `D-Threshold-VD` $\in \mathsf{P}$, $O(n^{11})$)

Let $Y := V \setminus X$. Equivalently, decide whether $G[X]$ is threshold and $\max \{ |Z| : Z \subseteq Y,\; G[X \cup Z] \text{ is threshold} \} > |Y| - |X|$.

1. **Lemma 1 (Creation-order / split-chain characterization; Chvátal–Hammer 1977):** A finite simple graph $H$ is threshold ($\{2K_2, C_4, P_4\}$-free) iff $V(H)$ partitions into a clique $K$ and an independent set $I$ with a total order $\prec$ satisfying $uv \in E(H) \iff u \prec v$ for all $u \in I, v \in K$, equivalently iff the bipartite graph $B_H(I, K)$ is $2K_2$-free (a *chain graph*).
2. **Lemma 2 (Split-partition reduction):** Fix split partitions $(K_X^0, I_X^0)$ of $G[X]$ and $(K_Y^0, I_Y^0)$ of $G[Y]$ in $O(n^2)$ time. Because a clique meets an independent set in at most one vertex, branching over all $(|K_X^0|+1)(|I_X^0|+1)(|K_Y^0|+1)(|I_Y^0|+1) = O(n^4)$ tuples $(a_X, b_X, a_Y, b_Y)$ reduces `D-Threshold-VD` to `MaxChainIns`: given disjoint $I_{\mathrm{fix}}, K_{\mathrm{fix}}, I_0, K_0$ where both $B[I_{\mathrm{fix}}, K_{\mathrm{fix}}]$ and $B[I_0, K_0]$ are $2K_2$-free, maximize $|I' \cup K'|$ over $I' \subseteq I_0, K' \subseteq K_0$ such that $B[I_{\mathrm{fix}} \cup I', K_{\mathrm{fix}} \cup K']$ is $2K_2$-free.
3. **Lemma 3 (Slot decomposition of $B[I_{\mathrm{fix}}, K_{\mathrm{fix}}]$):** The canonical alternating twin-blocks $B_0^{\mathrm{fix}}, \dots, B_{T-1}^{\mathrm{fix}}$ induce $2T + 1$ alternating gap/block slots $0, \dots, 2T$. Every vertex $v \in I_0 \cup K_0$ has a (possibly empty) contiguous compatible interval $[L(v), R(v)]$. Valid extensions correspond exactly to non-decreasing slot assignments and total orders $\prec_Y$ on $I' \cup K'$ respecting $B[I_0, K_0]$ and opposite-side neighborhood monotonicity within each block slot.
4. **Lemmas 4–5 (Exact alternating-run staircase DP):** Order $I_0 = (u_0, \dots, u_{a-1})$ by non-increasing $|N_{B_0}(u_i)|$ and let $\alpha(k) := |N_{B_0}(k)|$ for $k \in K_0$, so $u_i k \in E_B \iff i < \alpha(k)$. Letting $0 = c_0 < \dots < c_M = a$ be the sorted distinct values in $\{0, a\} \cup \{\alpha(k) : k \in K_0\}$, the optimal solution decomposes into strictly alternating $\mathrm{K}$-runs and $\mathrm{I}$-runs over disjoint intervals $[c_r, c_p]$ and $[c_p, c_{r'})$ (with empty opposite-side runs merging adjacent same-side runs cleanly, avoiding ordering locks from deleted vertices). Across all slots, the number of distinct boundary states $(s, \sigma)$ is at most $4T + 1 + |I_0 \cup K_0| \le 4n + 1 \le 7n + 3 = O(n)$. A `best_slice` helper places each vertex whose clipped interval contains a gap or same-type slot for free and solves independent maximum-weight subset chains on forced opposite-type slots. In the deterministic worst-case RAM model (boolean vectors of length $|V_{s^*}|$ grouped by trie/radix sort, integer state IDs, backpointers), each tuple takes $O(n^7)$ time and the full algorithm runs in **$O(n^{11})$** strongly polynomial time.
5. **Immediate corollary (non-record claim):** Standard iterative compression (with guards $k \ge n \Rightarrow \text{YES}$ and $|X| \le k \Rightarrow S_i := X$) yields an $O(2^k n^{12})$-time FPT algorithm for general `Threshold Vertex Deletion` parameterized by solution size $k$ (stated without claiming it beats specialized branching bounds in the literature).

**Non-claims:** Does not resolve the general dichotomy for all hereditary classes $\Pi$ with ($\le 1$)-all stars in $\mathcal{H}$, nor directed `D-Π-VD`, nor edge-deletion `D-Π-VD`.

## Prior-Art & Novelty Summary

- **Local repository:** `0` sibling targets across `3,666` `targets/*/TARGET.md` files and `RESULTS.md`; `tools/novelty_grep.py` returned `0` lines across `0/962` files; `isitsolved.com`, `lefttosolve.com` (`65,351` URLs), `hexagonmath.org` (`6` sitemaps, `11,344` URLs), `HAL`, `Figshare`, and `GitHub` returned `0` relevant hits.
- **Citations:** OpenCitations v2 `OCv2 = 1` and Semantic Scholar `S2 = 1` (`CorpusId: 11935556`, `DBLP: conf/walcom/GuoS14` prelim.): Christian Komusiewicz, *"Tight Running Time Lower Bounds for Vertex Deletion Problems"*, *ACM TOCT* **10**(2), Art. 6 (April 2018), `10.1145/3186589`.
- **Full-text PDFs scanned:** `4` non-self OA PDFs (`103` pp., `1,986,773` B; `5` PDFs / `132` pp. including the VoR): `arXiv:1511.05449` (`19` pp., Komusiewicz *ACM TOCT* `10.1145/3186589` — ref. `[13]` NP-hardness/$\Omega$-sequences only), `arXiv:2001.06867` (`49` pp., Crespelle–Drange–Fomin–Golovach survey — `0` hits), `arXiv:1906.10012` (`7` pp., Tsur *IPL* 2021 `STVD` $O^*(2.733^k)$ branching only), and `arXiv:1505.00612` (`28` pp., Drange–Dregi–Lokshtanov–Sullivan — edge editing/completion/deletion only).
- **Web searches (`15` queries):** `0` prior polynomial-time algorithms for `D-Threshold-VD` or $O^*(2^k)$ iterative-compression algorithms for `Threshold Vertex Deletion` found.
- **Disclosed residuals:** closed `10.1016/j.tcs.2020.08.028` (Choudhary–Jain–Krithika–Sahlot, *CIAC 2019*/*TCS 2020*, `STVD` $O^*(2.7913^k)$ branching), `conf/walcom/GuoS14` prelim., and unavailable/skipped external indices (`Zenodo`, `DataCite` timeout on `jgaa.00339`, and skipped citation services).

## Finite Sanity Check (`verify.py`)

Pure-integer, AST-self-audited script `verify.py` (`783` L, `26,661` B, SHA-256 `df02f43684aac96173eb001cde811ce278bb6125d7ad5313c571a229205240e5`), executed via `.venv/bin/python -B -W error -u verify.py` (exit `0`, `0.837s` wall / `0.83s` user / `0.01s` sys). **Finite sanity check only**, not a proof of the universal theorem.

Static token counts (`verify.py` AST denylist/type checks + docstring + single `open`): `eval:1, exec:1, compile:1, float:3, complex:3, pow:1, divmod:1, round:1, abs:1, __import__:1, input:1, globals:1, locals:1, vars:1, __subclasses__:1, __globals__:1, __builtins__:1, __code__:1, open:2`.

```text
AST_SELF_AUDIT=PASS imports=['ast', 'sys'] binops=['Add', 'BitAnd', 'BitOr', 'LShift', 'Mult', 'Sub'] augops=[] unops=['Not', 'USub'] fconsts=0 cconsts=0 open_calls=1 bad_names=0 bad_attrs=0 nodes=6709
JGAA339_PUSH_OK edge_cases=8 random=1200 yes=663 no=537 nonthresh_x=86 wit_2k2c4p4_ok=1114 max_states=16 tvd_ic=80(yes=58,no=22) ALL_CHECKS_PASSED
```
