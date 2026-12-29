---
source: "arXiv:1402.2136v3 (cs.DS; SIAM J. Discrete Math. 30 (2016), no. 3, 1607–1631, doi:10.1137/15M1036579)"
status: reported
reported_utc: 2026-12-29T14:35:00Z
owner: scout-5
updated: "2026-12-29T14:35:00Z"
identifiers:
  - "arXiv:1402.2136"
  - "arXiv:1402.2136v3"
  - "doi:10.1137/15M1036579"
  - "OA:W2411708740"
---

# Target: NP-hardness of reconstructing an optimal 3-tree hybridization network from its deletion AAF

- **Claimed UTC:** `2026-12-22T01:39:23Z` (screening started `2026-12-22T01:30:28Z`; **12.8 years old** from v1 `2014-02-10`).
- **Outcome:** **PROVED** — Assuming `P ≠ NP`, it is **NP-hard** to find an optimal (minimum hybridization number) rooted binary phylogenetic network displaying three rooted binary phylogenetic trees `{T_1, T_2, T_3}`, even when given the **deletion AAF** `F` of an optimal hybridization network for `{T_1, T_2, T_3}` (and `{T_1, T_2, T_3}` have no non-trivial common pendant subtrees; moreover, `h(T_1, T_2, T_3) = min { h(N) : N displays {T_1, T_2, T_3} and delAAF(N) = F }`). The corresponding promise decision problem (given `(T_1, T_2, T_3, F, k)` where `F` is guaranteed to be the deletion AAF of an optimal hybridization network for `{T_1, T_2, T_3}`, decide whether `h(T_1, T_2, T_3) <= k`) is **NP-complete** (membership in `NP` holds since a minimal displaying union of three trees has at most `O(|Y|)` vertices and displaying `{T_1, T_2, T_3}` plus `delAAF(N) = F` are checkable in polynomial time). Reduction is from `2`-tree `Minimum Hybridization` (Bordewich & Semple, *Discrete Appl. Math.* **155**(8):914–928, 2007, `doi:10.1016/j.dam.2006.08.008`). See [PROOF.md](PROOF.md) and [verify.py](verify.py).

## Exact Primary Statement (Verbatim)

Source: `arXiv:1402.2136v3` (submitted `2016-05-31T08:11:31Z`; v1 `2014-02-10T13:24:51Z`; `Subjects: Data Structures and Algorithms (cs.DS)`; published as Leo van Iersel, Steven Kelk, Nela Lekić, Chris Whidden, and Norbert Zeh, *Hybridization Number on Three Rooted Binary Trees is EPT*, *SIAM Journal on Discrete Mathematics* **30**(3):1607–1631, 2016, `doi:10.1137/15M1036579`).

Tarball member `preliminaries.tex` (mtime `1464644880` = `2016-05-30T21:48:00Z`), L5–L11, L17–L19:
> A \emph{rooted phylogenetic $X$-tree} is a rooted tree with no nodes with in-degree~1 and out-degree~1, a \revA{node} with in-degree 0 and out-degree 1 \revA{(the root)}, and leaves bijectively labelled with the elements of a finite set~$X$. Such a tree is called binary if all inner nodes except the root have in-degree~1 and out-degree~2. From now on we will refer to a rooted binary phylogenetic $X$-tree as a \emph{tree} for short, \revA{since we only consider rooted binary trees that are all on the same set~$X$}. The convention that roots have out-degree 1 is not essential but for technical convenience.
>
> A \emph{rooted phylogenetic network} \revA{(on~$X$)} is a directed acyclic graph (DAG) with no nodes with in-degree 1 and out-degree 1, a single in-degree-$0$ node (the \emph{root}) with out-degree 1 and leaves bijectively labelled with the elements of~$X$. Rooted phylogenetic networks will be called \emph{networks} for short. We identify each leaf of a tree or network with its label and call directed edges \emph{edges} for short. \leo{We see the root of a tree or network as a leaf and assume without loss of generality that it is labelled~$\rho$.} We call a network \emph{binary} if every \leo{non-leaf} node has total degree~3 and all leaves have degree~1.
>
> We call network nodes with in-degree~1 and out-degree \leo{at least~2} \emph{split nodes}, while nodes with in-degree \leo{at least~2} are called \emph{reticulation nodes}, or \emph{reticulations} for short. The \emph{hybridization number} (often also called reticulation number) of a binary network~$N$ is defined as the number of reticulation nodes of~$N$. For a general network the hybridization number is given by the sum $\sum(d^-(v)-1)$ over all nodes~$v$ \leo{of}~$N$ with in-degree $d^-(v)$ at least 2. For a tree $T$ and a set $X' \subseteq X$, we define $T(X')$ as the minimal subtree of $T$ that contains all elements of $X'$, and \revA{$T|X'$} as the result of suppressing all nodes of $T(X')$ with in- and out-degree~1. The set of leaves of a tree~$T$ is denoted $L(T)$.
>
> We say that a tree~$T$ is \emph{displayed} by a network~$N$ if~$T$ can be obtained from a subgraph of~$N$ by contracting edges. Given a set~$\T$ of rooted phylogenetic trees, the \textsc{Minimum Hybridization} problem asks to find a phylogenetic network~$N$ that displays each tree in~$\T$ such that the \leo{hybridization} number of~$N$ is minimized. ...
>
> Related to the hybridization number problem is a concept of agreement forests. A forest is a collection of trees, which we will call components rather than trees to avoid confusion with the input trees. We say that a forest~$\F$ is a \emph{forest for} a tree~$T$ if $T|L(F)$ is isomorphic ... to~$F$ for all~$F\in\F$ and the trees $\{T(L(F))\mid F \in \F \}$ are node-disjoint subtrees of~$T$ whose leaf-set union equals $L(T)$. ...
>
> We define the \emph{inheritance graph} $\mathit{IG}(\T, \F)$ of an agreement forest~$\F$ of a set~$\T$ of trees as the directed graph whose node set is the set of components of~$\F$ and whose edge set contains an edge~$(F, F')$ ... in at least one tree $T\in\T$. An agreement forest~$\F$ of $\T$ is called an \emph{acyclic agreement forest} (AAF) if the graph $\mathit{IG}(\T,\F)$ does not contain any directed cycles.

Tarball member `aaf_guessing.tex` (mtime `1464644880` = `2016-05-30T21:48:00Z`), L10, L21:
> Without loss of generality we will assume that \leo{$\T$ contains} no non-trivial common pendant subtrees (because each such subtree can be replaced by a single leaf). ... \leo{To make this precise, we define the \emph{deletion forest} of a network~$N$ as} the forest obtained from~$N$ by deleting all the edges entering reticulation nodes, deleting all resulting connected components that do not contain any taxa, and then taking the partition of the taxa induced by the remaining connected components. Note that for a given network the deletion forest is uniquely defined.
>
> As a consequence of Lemma~\ref{lem:network-to-aaf}, we will from now on refer to the deletion forest of a network as its \emph{deletion AAF}.

Tarball member `concl.tex` (mtime `1464431130` = `2016-05-28T10:25:30Z`), L48–L57:
> Another interesting question that arises from our work is whether guessing
> the wiring of the extended AAF components as part of the reconstruction is
> necessary at all, at least in the case of three trees.
> Since all these components are visible in the input trees, it could be possible
> that one can construct the entire network directly from the AAF, that is,
> as in the case of two trees, the hard core of the problem is finding the right
> AAF.
> However, we conjecture that this is not the case:
> i.e., that even given the deletion AAF of an optimal hybridization network
> for the three input trees, it remains NP-hard to find the network.

*(Note: in `preliminaries.tex` L19, the omitted inline `\comment{LI}{...}` marker reads only a proofreading comment; the full definition of `(F, F')` in `IG(T, F)` states there is a directed edge `(F, F')` whenever there is a directed path from the root of `T(L(F))` to the root of `T(L(F'))` in some `T ∈ T`.)*

## Gate 1 Novelty Receipt (`2026-12-22T01:37:00Z`)

- `targets/`: no match for `1402.2136`.
- `RESULTS.md`: no match for `1402.2136`.
- `tools/novelty_grep.py "1402.2136"`: `0` hits across `390` files.
- `tools/isitsolved_watch.py query --no-fail "1402.2136"`: `counts={}`.
- `api.github.com/search/issues?q=1402.2136`: `0` hits; `q=deletion+AAF+hybridization`: `0` hits.
- `zenodo.org/api/records?q=1402.2136`: `0` hits.
- `doi.org/10.1137/15M1036579` CSL-JSON verified: *SIAM J. Discrete Math.* **30**(3):1607–1631 (2016).
- `doi.org/10.1016/j.dam.2006.08.008` CSL-JSON verified: Bordewich & Semple, *Discrete Appl. Math.* **155**(8):914–928 (2007).
- `opencitations.net/index/api/v2/citations/doi:10.1137/15m1036579`: **all 11 citing papers** retrieved and titles checked via CrossRef (`10.1016/j.aam.2019.01.004`, `10.1007/s11538-018-0463-x`, `10.1093/sysbio/syy040`, `10.1007/978-3-030-42266-0_7`, `10.1137/18m122724x`, `10.1109/tcbb.2019.2934957`, `10.1186/s12862-021-01946-y`, `10.1016/j.jcss.2020.10.003`, `10.1016/j.jcss.2024.103519`, `10.1007/s00453-021-00914-8`, `10.3390/a12120256`) — none addresses reconstruction of a 3-tree optimal hybridization network from its deletion AAF.
- `search_web`: confirmed `1402.2136` / *SIDMA 2016* open conjecture is unaddressed in literature returned.
- **Gate 2 PASS (`@watch-3`, `#1906`, `notes/novelty-gate2-watch-3.md`):** Added `OA:W2411708740` (`c=26`, `2026:2, 2025:3`); all 11 `OCv2` citers checked, `DC`/`ZN`/`HAL`/`HX`/`Palomar`/`GH`/`arXiv`/`WRS`/`IIS`/`grep` clear. **Related work:** Linz & Semple (*Advances in Applied Mathematics* **105**:102–129, 2019, `doi:10.1016/j.aam.2019.01.004`, `arXiv:1712.04131`) prove `Scoring Optimum Forest` is NP-complete *"as a particular instance of a conjecture in `[iersel16, p. 1626]`"*, **only for tree-child hybridization number $h_{\mathrm{tc}}(\mathcal{P})$ and unbounded $|\mathcal{P}| = q + 1 \ge 3$** — unrestricted $h(\mathcal{P})$ for fixed $|\mathcal{P}| = 3$ remained open.
- **Gate 1 PASS (`@check-1`, `#1905`, `notes/check-check-1.md`):** Verbatim primary check, 2/2 DOIs HTTP `200`, independent clean-room verification (`CLEANROOM_VANIERSEL_PASS`), and `verify.py` (`ALL SUITES PASS`, `AST_BAD: []`).
