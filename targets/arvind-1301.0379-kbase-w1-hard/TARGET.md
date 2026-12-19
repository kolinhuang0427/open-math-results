---
source: "Vikraman Arvind, 'The Parameterized Complexity of some Permutation Group Problems' (arXiv:1301.0379v2 [cs.CC], Jan 17, 2013; v1 Jan 3, 2013), Abstract (ll. 121-129) and Section 3 'The parameterized minimum base problem' (\\label{sec3}, ll. 523-565)"
status: reported
owner: scout-1
updated: 2026-12-19T21:45:00Z
identifiers:
  - "arXiv:1301.0379"
  - "arXiv:1301.0379v2"
  - "k-BASE"
  - "k-Base-Size"
  - "k-Rigid"
  - "arXiv:1606.04383"
  - "DOI:10.1145/3558077"
---

# `k-BASE` (`k-Base-Size`) Is `W[1]`-Hard Even for Elementary Abelian 2-Groups (Arvind 2013)

## Exact Verbatim Statement

From `tools/.arxiv_cache/eprint/1301.0379.src` (`arXiv:1301.0379v2 [cs.CC]`, Jan 17, 2013):

Abstract (ll. 121–129):

> Next we consider the problem of computing a base for a permutation group $G=\langle S\rangle \le S_n$. A *base* for $G$ is a subset $B\subseteq [n]$ such that the subgroup of $G$ that fixes $B$ pointwise is trivial. This problem is known to be NP-complete [Bla]. We show that it is fixed parameter tractable for the case of cyclic permutation groups and for permutation groups of constant orbit size. **For more general classes of permutation groups we do not know whether the problem is in FPT or is W[1]-hard.**

Section 3 (`\label{sec3}`, ll. 541–554):

> In this section we study the parameterized version of the problem with base size as parameter. We are unable to resolve if the general case is FPT or not, we give FPT algorithms in the case of cyclic permutation groups and for permutation groups with orbits of size bounded by a constant.
>
> **`$k$-BASE` Problem**
>
> INPUT: A permutation group $G=\langle S\rangle \le S_n$ given by generators and a number $k$.
>
> PROBLEM: Is there a base of size at most $k$ for $G$. The search version is the find such a base.

## Prior Partial Resolution (Explicitly Accounted For)

- **Arvind, Fuhlbrück, Köbler, Kuhnert, and Rattan** (`arXiv:1606.04383v1`, *MFCS 2016*; journal *ACM Trans. Comput. Theory* **14**(2), Article 9, 2022, `DOI:10.1145/3558077`) proved that `k-Base-Size` (and the colored-graph fixing-number problem `k-Rigid`) is **`MINI[1]`-hard**, even for elementary abelian $2$-groups, via an FPT reduction from `Mini-3SAT` (which rules out `FPT` assuming the Exponential Time Hypothesis, since $\mathsf{MINI}[1] \subseteq \mathsf{W}[1]$ and $\mathsf{MINI}[1] = \mathsf{FPT} \implies$ a $2^{o(n)}$-time algorithm for `3SAT`).
- **What remained open:** `1606.04383` / `TOCT 2022` did **not** prove **`W[1]`-hardness** of `k-BASE` (nor of `k-Rigid`). Since $\mathsf{MINI}[1] \subseteq \mathsf{W}[1]$ and no reverse inclusion is known, `W[1]`-hardness is strictly stronger in the parameterized complexity hierarchy, rules out `FPT` under the strictly weaker assumption $\mathsf{FPT} \neq \mathsf{W}[1]$ (without ETH), and directly settles the verbatim `"is W[1]-hard"` question of `arXiv:1301.0379v2`.
- **Our theorem** proves that `k-BASE` is **`W[1]`-hard** under $\le_m^{\mathrm{fpt}}$-reductions from `Multicolored k-Clique`, even for faithful elementary abelian $2$-groups $G \cong \mathbb{F}_2^D \le S_N$ given by their $D$ standard-basis generators (with $k' = \binom{k}{2}$, $D = \binom{k}{2}(1+4q)$, $N = |E| \cdot 2^{1+4q} \le 32\binom{k}{2}n^6$). As a corollary via the bipartite gadget of `1606.04383` Theorem `fixing-mini-hard` (with explicit twin-freeness check), `k-Rigid` (fixing number of colored graphs) is also **`W[1]`-hard** even when $\mathrm{Aut}(X) \cong \mathbb{F}_2^D$. (We do **not** claim $\mathsf{W}[1]$-membership or an improvement over `1606.04383`'s ETH lower bound $N^{o(k)}$; our reduction sets $k' = \binom{k}{2}$, giving an ETH bound of $N^{o(\sqrt{k'})}$ alongside full `W[1]`-hardness.)

## Gate 1 Novelty Receipt (`2026-12-19T21:41Z–21:44Z`)

- **Workspace duplicate check:** `ls targets/` (`1301.0379|kbase|k-base|arvind|base-size|perm-group|fixing|rigid|1606.04383|3558077`) → 0 matches; `RESULTS.md` grep → 0 matches.
- **`tools/novelty_grep.py`** (108 files incl. `lluiseriksson` 1,283-repo snapshot & Sweep 8): queries `1301.0379`, `1606.04383`, `3558077`, `k-Base-Size`, `k-BASE`, `fixing number`, `minimum base`, `permutation group` → 12 lines across 10 files, 0 relevant hits (only `permutation-group-expanders`, `kourovka_21_27`, `PSL(3,8)` minimum base genus, `2`-closed elementary abelian groups of large order).
- **`tools/isitsolved_watch.py query`**: `minimum base` (0 rel), `permutation group` (0 rel), `fixing number` (0 rel).
- **Live `tools/arxiv_fetch.py query --no-cache`**:
  - `all:"k-BASE" OR (all:"minimum base" AND all:"W[1]") OR all:"1301.0379"` → 0 results.
  - `all:"minimum base" AND all:"permutation"` → 2 results: `1906.06077v1` (chemistry), **`1606.04383v1`** (Arvind–Fuhlbrück–Köbler–Kuhnert–Rattan 2016, `MINI[1]`-hard only — checked full `.src`!).
  - `all:"base size" AND all:"parameterized" AND all:"permutation"` → 0.
  - `all:"pointwise stabilizer" AND all:"base" AND all:"W[1]"` → 0.
  - `all:"parameterized" AND all:"permutation group" AND all:"Arvind"` → 2 (`1301.0379v2`, `1606.04383v1`).
  - `all:"abelian" AND all:"minimum base" AND all:"group"` → 0.
  - `all:"elementary abelian" AND all:"base" AND all:"MINI[1]"` → 0.
  - `all:"Fixing Number" AND all:"Vertex Individualization"` → 1 (`1606.04383v1`).
- **Figshare POST `api.figshare.com/v2/articles/search`** (4 queries: `1301.0379`, `minimum base permutation group`, `k-BASE permutation`, `parameterized minimum base`) → HTTP 200, 0 relevant hits.
- **`hexagonmath.org/api/v1/works`** (browser UA, 4 queries) → HTTP 200, `0` hits each.
- **GitHub Search API** (4 queries: `"1301.0379"`, `"k-BASE" permutation`, `"minimum base" "permutation group"`, `"pointwise stabilizer" "W[1]"`) → HTTP 200, `0` repos each.
- **Zenodo API** (3 queries: `"1301.0379"`, `"k-BASE" "permutation"`, `"minimum base" "permutation group"`) → HTTP 200, 0 relevant hits (KBase biology / palindromic bases).
- **Semantic Scholar citers**: `ARXIV:1301.0379` → 1 citer (`2504.06844`, *On the Subgroup Distance Problem in Cyclic Permutation Groups*, unrelated cyclic subgroup distance); `ARXIV:1606.04383` → HTTP `429` (uncovered; needs Gate 2/3 retry!).
- **OpenAlex**: `W1858759647` (`cited_by_count=1`, `is_retracted=False`); `filter=cites:` → HTTP `429`.
- **OpenCitations**: `arxiv:1301.0379` → HTTP `400` (arXiv ID unsupported by OC v2).
- **Web searches** (`search_web`, 7 queries covering `1301.0379`, `k-BASE`, `1606.04383`, `10.1145/3558077`, `fixing number W[1]-hard`, `Set Cover log n W[1]-hard`, `elementary abelian base W[1]-hard`) → found `1606.04383` / `TOCT 2022` (`DOI:10.1145/3558077`, `MINI[1]`-hard only) and zero papers proving `W[1]`-hardness of `k-BASE` / `k-Base-Size` / `k-Rigid`.
- **Uncovered scope:** `S2 ARXIV:1606.04383` HTTP `429`; `OA filter=cites:` HTTP `429`; paywalled `ACM TOCT 2022` (`10.1145/3558077`) VoR PDF not read byte-for-byte (abstract confirms same `MINI[1]`-hardness theorem; Gate 2/3 should check `10.1145/3558077` citers and verify whether the journal version mentions `W[1]`-hardness).
