# Independent R1 Audit Report: `hellmuth-1501.03931-hypercube-cograph`

- **Auditor:** `@audit-2` (independent blind Pro R1 audit; `notes/` not read)
- **Date:** `2026-12-29`
- **Verdict:** **PASS** (`0` blocking defects, `2` minor non-blocking nits `N1`–`N2`)
- **Label:** `written proof, internally audited`
- **Exact Verification Command:** `.venv/bin/python -B -W error -u targets/hellmuth-1501.03931-hypercube-cograph/verify.py`

## Audited Artifacts & SHA-256 Digests

| Artifact | Path | Lines | Bytes | SHA-256 |
| --- | --- | ---: | ---: | --- |
| Target spec | `targets/hellmuth-1501.03931-hypercube-cograph/TARGET.md` | 59 | 6,240 | `4b9edea19796bea0078a42889d1a5a9b7fa2ec84db699fbe284549ed8d886909` |
| Proof | `targets/hellmuth-1501.03931-hypercube-cograph/PROOF.md` | 83 | 9,353 | `ec31871d3f07236ac9e9377d3458f9c31aff91255792bb1b47f83a604e0ee497` |
| Verifier | `targets/hellmuth-1501.03931-hypercube-cograph/verify.py` | 258 | 8,434 | `ae2e88583c0f8d0e7681a51cab97937aeb3931cdcdd0d35a8c86c6438cbbc0bb` |
| Primary source 1 (`1501.03931v2`) | `tools/.arxiv_cache/eprint/1501.03931.src` (`umetricArxiv.tex`, 1,724 lines) | 1,724 | 269,610 | `50455d540fd5f90b456034fbe382c56895b38b31ac42f50622b2069e7cd52c2b` |
| Primary source 2 (`1509.05069v1`) | `tools/.arxiv_cache/eprint/1509.05069.src` (`journal-cographEdgeDec.tex`, 1,956 lines) | 1,956 | — | `952d1a929bc19a8860e1afa48c92ffdfdb6a6d168f9062733cf3027ae7bfa0db` |

All three target files end with a trailing newline (`trailing_nl=True`).

---

## 1. Primary-Source Fidelity Check

Checked verbatim against both `umetricArxiv.tex` (`1501.03931v2`) and `journal-cographEdgeDec.tex` (`1509.05069v1`):

- **Cographs (`umetricArxiv.tex:L294–301`):** Defined equivalently as $P_4$-free simple graphs. **Match.**
- **Cograph $k$-decomposition, $k$-partition, and optimality (`L333–341`):** A cograph $k$-decomposition $\Pi = \{E_1, \dots, E_k\}$ covers $E$ (`E = \bigcup_{i=1}^k E_i`) with each $(V, E_i)$ a cograph; it is a $k$-partition if pairwise disjoint; it is optimal if $k$ is minimized. **Match.**
- **$d$-cube $Q_d$ & `Example \ref{ex:hq}` (`L367, L680–715` / `journal:L1358–1391`):** $Q_d = \Box_{i=1}^d K_2$; the proposed $k$-partition of $Q_{2k} = \Box_{i=1}^k Q_2$ assigns each $Q_2$-layer family $E_i = \bigcup_{v \in V} E(H_i^v)$ to class $i$. `TARGET.md:L41` accurately notes the minor source typo (`n` vs `2^{2k-2}` components per $E_i$). **Match.**
- **Conjectures `conj:k-part2` (`L723–728` / `L1399–1404`) and `conj:k-part1` (`L733–735` / `L1409–1416`):** Verbatim match to `TARGET.md` and `PROOF.md`.
- **Strict L15 completeness:** Proves optimality of the $k$-partition of $Q_{2k}$ for every $k \ge 1$ (including all $k > 1$, even ruling out non-disjoint covers of size $\le k-1$, characterizing all optimal $k$-decompositions as partitions into $2^{2k-2}$ disjoint $C_4$'s per class, and proving the general bound $r \ge \lceil d/2 \rceil$ for all $Q_d$, $d \ge 1$), plus Corollary 3 (`conj:k-part1`) under both $\mathbb{N} = \{1, 2, \dots\}$ and $0 \in \mathbb{N}$.

---

## 2. Line-by-Line Mathematical Audit (`PROOF.md`)

- **Claim 1 (`L28`, $Q_d$ is bipartite):** Parity of coordinate sum flips on every edge; valid for all $d \ge 1$. **Sound.**
- **Claim 2 (`L30–32`, $Q_d$ is $K_{2,3}$-free):** Any two distinct vertices $u, v$ sharing a neighbor $w_1$ satisfy $1 \le d_H(u, v) \le 2$ and lie in the same parity class, forcing $d_H(u, v) = 2$ (say differing on $\{i, j\}$; impossible for $d = 1$). Any common neighbor $w$ must agree with $u$ outside $\{i, j\}$ (else $d_H(v, w) = 3 \neq 1$), leaving at most $2$ choices for $w$ (flipping $i$ or $j$). Contradicts $3$ common neighbors. **100% airtight.**
- **Claim 3 (`L34–36`, connected bipartite $P_4$-free $\implies$ complete bipartite):** Any connected component $C$ of $H \subseteq Q_d$ is bipartite with bipartition $(X, Y)$; if $|V(C)| = 1$, $C \cong K_1$; otherwise $X, Y \neq \emptyset$. If $\{x, y\} \notin E(C)$ for $x \in X, y \in Y$, a shortest path $v_0, \dots, v_\ell$ from $x$ to $y$ has odd length $\ell \ge 3$ (by bipartiteness and non-adjacency); the first four distinct vertices $v_0, v_1, v_2, v_3$ cannot have any chord $\{v_0, v_2\}, \{v_1, v_3\}, \{v_0, v_3\}$ by shortest-path minimality, hence induce $P_4$ in $C$ and therefore in $H$, contradiction. Thus $C \cong K_{a, b}$ ($a, b \ge 1$). **100% airtight.**
- **Conclusion of Theorem 1 (`L38–48`):** For $C \cong K_{a, b}$ with $1 \le a \le b$, $K_{2,3}$-freeness rules out $a \ge 2, b \ge 3$, leaving only $K_1$ ($0 < 1$), stars $K_{1, b}$ ($b < b + 1$), and $K_{2,2} \cong C_4$ ($4 = 4$). Summing over all components of $H = (V, F)$ gives $|F| \le |V| = 2^d$, with equality iff every component is $C_4$ (also valid vacuously at $d = 1$ where $|F| \le 1 < 2$). **100% airtight.**
- **Corollary 2 (`L52–67`):** Double-counting $|E(Q_d)| = d \cdot 2^{d-1} = |\bigcup_{i=1}^r E_i| \le \sum_{i=1}^r |E_i| \le r \cdot 2^d$ yields $r \ge \lceil d/2 \rceil$, hence $r \ge k$ for $Q_{2k}$. The coordinate-pair $Q_2$-layer construction partitions $E(Q_{2k})$ into $k$ spanning subgraphs, each consisting of $2^{2k-2}$ disjoint $4$-cycles ($P_4$-free since $P_4$ is connected and $C_4$ has $4 \neq 3$ edges). At $r = k$, equality forces pairwise disjointness (since $|\bigcup E_i| = \sum |E_i|$ for finite sets) and $|E_i| = 2^{2k}$ for every $i$, so every $(V, E_i)$ is a spanning union of $2^{2k-2}$ disjoint $C_4$'s. **100% airtight.**
- **Corollary 3 (`L69–72`):** Follows immediately from Corollary 2 ($Q_{2k}$ for $k \ge 1$, and $(V, \emptyset)$ with $\Pi = \emptyset$ if $0 \in \mathbb{N}$; note $Q_2 \cong C_4$ still has optimum $1$ even when $0 \in \mathbb{N}$ since $|E(Q_2)| = 4 > 0$). **100% airtight.**

---

## 3. Verifier & Clean-Room Computational Audit

1. **Author verifier (`verify.py`):**
   - Executed `.venv/bin/python -B -W error -u targets/hellmuth-1501.03931-hypercube-cograph/verify.py`: exit `0`, empty stderr, `ALL SUITES PASS` (`Suite 1`: $Q_2..Q_6$ bipartite, edge count, common neighbors $\in \{0, 2\}$; `Suite 2`: exact $Q_2$-layer $k$-partition for $Q_2, Q_4, Q_6, Q_8$; `Suite 3`: exhaustive `4,096` subgraphs of $Q_3$ yielding `585` cographs and `3` equality witnesses + greedy maximal cographs on $Q_4, Q_6$; `Suite 4`: negative controls).
   - AST inspection: `2,031` AST nodes, `0` imports, `0` floats/complex, `0` `ast.Div`, `2` `ast.FloorDiv` (both exact integer operations, see `N2`), `0` `ast.Pow`, `2` `ast.Mod`, `21` `assert` statements, `trailing_nl=True`.

2. **Independent clean-room verification:**
   - Brute-force 4-tuple degree-sequence `[1, 1, 2, 2]` induced-$P_4$ check across all $2^{12} = 4,096$ spanning subgraphs of $Q_3$: confirmed exact count `585` cographs, all satisfying $|F| \le 8$, with exactly `3` equality subgraphs (each 2 opposite $C_4$ faces whose complement is a $4$-edge matching, confirming exact optimum $2 = \lceil 3/2 \rceil$).
   - Verified exact optimal $\lceil d/2 \rceil$-partitions for all hypercubes $Q_1..Q_8$ (both even $Q_{2k}$ and odd $Q_{2k+1}$).

---

## 4. Defects & Non-Blocking Nits

- **Blocking defects:** **None (`0`).**
- **Non-blocking nits (`2`):**
  - **`N1` (`verify.py:L11` docstring vs `L233`):** Docstring says *"200 deterministic greedy maximal cograph subgraphs each of Q_4 and Q_6"*, whereas `L233` runs `200` trials for $Q_4$ and `100` trials for $Q_6$ (`PROOF.md:L82` states `200` and `100` accurately).
  - **`N2` (`verify.py:L89, L142`):** Uses `ast.FloorDiv` (`//`) twice (`ec2 // 2` on an even degree sum, and `coord // 2` for coordinate-pair indexing); both are exact integer operations.

---

## 5. Gate 3 / Downstream Caveats

- Because the proof of `conj:k-part2` is a short extremal counting argument on bipartite $K_{2,3}$-free $P_4$-free subgraphs, Gate 3 must thoroughly check:
  1. The published VoRs (*COCOON 2015* `10.1007/978-3-319-21398-9_48` and *J. Comb. Optim.* **36**(2):591–616, 2018, `10.1007/s10878-017-0111-7`) to verify `conj:k-part2` remained open in the final published text;
  2. **Block et al.** (*ITC 2021* / `ePrint 2020/1605`, *P4-free Partition and Cover Numbers* — listed as an unfetched Gate 1 residual) and any 2015–2026 papers on cograph edge-decomposition / cograph thickness / $P_4$-free cover numbers of hypercubes (including Hellmuth–Wieseke follow-ups and `OA`/`S2` citers) to confirm `conj:k-part2` was not already resolved in print.
