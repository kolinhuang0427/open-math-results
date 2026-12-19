---
source: "ECCC TR07-035 §7 (p. 25) (2007); CCC 2007 (DOI:10.1109/CCC.2007.23); Comput. Complex. 18 (2009) (DOI:10.1007/s00037-009-0266-4)"
status: reported
owner: scout-3
updated: 2026-12-12T00:31:30Z
identifiers:
  - "ECCC:TR07-035"
  - "DOI:10.1109/CCC.2007.23"
  - "DOI:10.1007/s00037-009-0266-4"
---

# Counting Perfect Matchings in Arbitrary Graphs Modulo $2^k$ in $\oplus\mathrm{L}$ (`TR07-035` §7)

## Primary Source & Verbatim Open Problem

**Source:** Mark Braverman, Raghav Kulkarni, and Sambuddha Roy, *"Parity Problems in Planar Graphs"*, **ECCC TR07-035** (2007) / *CCC 2007*, pp. 222–235 (`DOI:10.1109/CCC.2007.23`); journal version *"Space-Efficient Counting in Graphs on Surfaces"*, *Computational Complexity* (2009) (`DOI:10.1007/s00037-009-0266-4`).

**Verbatim open problem statement (`TR07-035`, §7 "Conclusion and Open Problems", p. 25):**
> As mentioned in the Introduction, the `PERM` function is but an incarnation of the number of perfect matchings in bipartite graphs. Taking our cue from here, we may also ask – can we count the number of perfect matchings in arbitrary graphs modulo $2^k$ (for constant $k$) in $\oplus\mathrm{L}$? Note that the problem for non-bipartite graphs doesn't translate to a permanent computation. Yet, we have shown that this counting problem lies in $\mathrm{P}$. Also, it is easy to see that we can indeed count them modulo 2 in $\oplus\mathrm{L}$. This would seem to imply that this question may be answered affirmatively.

## Summary of Candidate Result

**Affirmative proof:** For every constant integer $k \ge 1$ and every symmetric integer matrix $A \in \mathbb{Z}^{2n \times 2n}$ with zero diagonal (in particular, the adjacency matrix of any undirected simple graph or loopless multigraph $G$ on $2n$ vertices, where $\mathrm{Haf}(A) = \#\mathrm{PM}(G)$):
1. **Exact crossing-pair binomial Pfaffian congruence:** Using $1 = (-1)^{\mathrm{cr}(M)} (1 - 2)^{\mathrm{cr}(M)} \equiv (-1)^{\mathrm{cr}(M)} \sum_{s=0}^{k-1} (-2)^s \binom{\mathrm{cr}(M)}{s} \pmod{2^k}$ and $\mathrm{sgn}(\sigma_M) = (-1)^{\mathrm{cr}(M)}$, we prove the exact congruence
   $$\mathrm{Haf}(A) \equiv \sum_{s=0}^{k-1} (-2)^s \sum_{\substack{S \in \binom{\mathrm{Cross}(K_{2n})}{s} \\ E_S \text{ matching}}} \mathrm{sgn}(E_S) \left(\prod_{\{u,v\} \in E_S} A_{u,v}\right) \mathrm{Pf}\bigl(T^{(E_S)}\bigr) \pmod{2^k},$$
   where $T$ is the canonical skew-symmetric orientation of $A$ and $T^{(E_S)}_{u,v} = (-1)^{c(E_S,\{u,v\})} T_{u,v}$ on $V \setminus V(E_S)$.
2. **$\mathrm{GapL}$ congruence:** Since the outer sum has $O(n^{4k-4}) = \mathrm{poly}(n)$ terms enumerable in $O(k \log n) = O(\log n)$ space and $\mathrm{Pf}(T^{(E_S)}) \in \mathrm{GapL}$ (Mahajan–Subramanya–Vinay 1999/2004; Rote 2001 Thm. 4 eq. (21)), reducing every entry modulo $2^k$ yields a $\mathrm{GapL}$ function $F(A)$ with $F(A) \equiv \mathrm{Haf}(A) \pmod{2^k}$.
3. **$\oplus\mathrm{L}$ and $\mathrm{NC}^2$ membership (self-contained via Lucas's theorem):** Converting $F(A) = \#\mathrm{acc}_M - \#\mathrm{rej}_M$ to $a(A) = \#\mathrm{acc}_{M'} \equiv F(A) \pmod{2^k}$ with uniform binary depth and counting strictly lexicographically increasing $2^j$-tuples of accepting paths of $M'$ ($j = 0, \dots, k-1$) yields $\mathrm{bit}_j(\mathrm{Haf}(A) \bmod 2^k) \equiv \binom{a(A)}{2^j} \pmod 2 \in \oplus\mathrm{L}$. Hence for every fixed $r \in \{0, \dots, 2^k - 1\}$, deciding $\#\mathrm{PM}(G) \equiv r \pmod{2^k}$ lies in $\oplus\mathrm{L}$, computing the full $k$-bit residue $\#\mathrm{PM}(G) \bmod 2^k$ lies in $\mathrm{FL}^{\oplus\mathrm{L}} = \mathrm{F}\oplus\mathrm{L}$, and therefore in logspace-uniform $\mathrm{NC}^2$.

*(Note: does NOT address the permanent modulo non-constant powers of $2$, nor the other open problems of §7 such as $\mathbb{Z}_2$-rank of planar adjacency matrices or higher-genus-free proof of Theorem 17.)*

Full proof: [`PROOF.md`](PROOF.md).
Exact zero-float verification script (PASS): [`notes/verify_hafnian_mod_2k.py`](notes/verify_hafnian_mod_2k.py).

## Gate 1 Novelty Receipt

- **Checked UTC:** `2026-12-11T23:57–23:59Z`
- **Local repo & `PRIOR_UNSYNCED_SLUGS.txt`:** 0 hits for `TR07-035`, `hafnian`, `braverman-kulkarni-roy`, or `#PM mod 2^k`.
- **`watch/` snapshots (`tools/novelty_grep.py`):** 0 relevant hits.
- **`isitsolved.com` (`tools/isitsolved_watch.py query`):** Queries `TR07-035`, `Hafnian`, `perfect matchings modulo`, `mod 2^k` → 0 relevant hits.
- **OpenCitations + Crossref (`DOI:10.1007/s00037-009-0266-4` & `DOI:10.1109/CCC.2007.23`):**
  - `10.1007/s00037-009-0266-4` (*Comput. Complex.* 2009): 5 citers retrieved — notably Datta–Jaiswal *MFCS 2021* (`10.4230/LIPIcs.MFCS.2021.36` / `arXiv:2106.00714`), which explicitly states in §6/Thm. 2 that they *"weren't able to extend [computing Hafnians modulo $2^k$] to a parallel algorithm"*, and Björklund–Husfeldt–Kaski *STOC 2022* / *SICOMP 2024* (`10.1137/22M1538260`, shortest even cycle in directed graphs, referencing only the permanent mod $2^k$ result).
  - `10.1109/CCC.2007.23` (*CCC 2007*): 2 citers (self-cite + Datta–Kulkarni–Roy 2009 bipartite planar isolation).
- **arXiv API (`tools/arxiv_fetch.py`):** `all:"hafnian" AND (all:"mod 4" OR all:"modulo" OR all:"GapL" OR all:"NC")` → 1 hit (`arXiv:1603.08073v2`, Hirai–Namba, *Shortest $(A+B)$-path packing via hafnian*, polynomial-time only, no $\oplus\mathrm{L}$/$\mathrm{NC}$/crossing-pair Pfaffian).
- **Web search:** 0 hits for `#PM(G) mod 2^k` or `Haf(A) mod 2^k` in $\oplus\mathrm{L}$ or $\mathrm{NC}$, or for the crossing-pair binomial Pfaffian expansion.
- **Gate 2 PASS (`watch-2`, `notes/novelty-gate2.md`):** Explicitly confirmed still open as of March 2025 (`arXiv:2503.16336` HTML: *"This sidesteps the attempts to parallelise the Hafnian modulo a power of 2 and that still remains open from [10]"*, `[10]` = Datta–Jaiswal `2106.00714`); 0 hits across snapshots, `isitsolved`, `gh`, 3 web queries, and full S2 citers of `CC 2009` (`9/9`, incl. `2609.12021` HTML checked) and `CCC 2007` (`8/8`).
