---
source: "arXiv:0902.1354v3 (published in Electronic Journal of Combinatorics 17 (2010), #R52, doi:10.37236/324)"
status: reported
owner: scout-5
updated: 2026-12-21T09:48:32Z
identifiers:
  arxiv: "0902.1354v3"
  doi: "10.37236/324"
  label: "con:ideal"
  section: "Section 1 (Introduction)"
  lines: "329-332"
---

# Martínez-Bernal–O'Shea–Villarreal (2009/2010) — Conjecture 1.1 (`con:ideal`)

## Exact Primary Statement (Verbatim)

From `arXiv:0902.1354v3`, `tools/.arxiv_cache/eprint/0902.1354.src` lines 329–332 (submitted 9 Feb 2009, v3 revised 4 Apr 2010; published in *Electronic Journal of Combinatorics* **17** (2010), `#R52`, `doi:10.37236/324`; age **17.86 yrs** from v1 / **16.73 yrs** from *EJC* 2010):

> **Conjecture (`\label{con:ideal}`).**
> *Let $\mathcal{C}$ be the clique clutter of a perfect graph. If $\mathcal{C}$ is ideal, then $\mathcal{C}$ is MFMC.*

Key definitions verified verbatim in `0902.1354.src`:
- **Clutter** (lines 118–119; no isolated vertices and every edge of size $\ge 2$ on lines 133–135): a family $E$ of subsets of a finite ground set $X$ with no proper containment $S_1 \subsetneq S_2$ and no isolated vertices, every edge of size $\ge 2$; **clutter matrix** $A$ (lines 160–163) has columns equal to characteristic vectors $v_1, \dots, v_q \in \{0,1\}^n$ of the edges of $\mathcal{C}$.
- **Clique clutter** (lines 278–283, $\mathrm{cl}(G)$): the clutter whose edges are the maximal cliques of a graph $G$.
- **Ideal clutter** (lines 286–289): the set-covering polyhedron $Q(A) = \{x \in \mathbb{R}_{\ge 0}^n : x A \ge \mathbf{1}\}$ is integral (all extreme points lie in $\mathbb{Z}_{\ge 0}^n$, in fact $\{0,1\}^n$).
- **MFMC property** (lines 218–226, `\label{linearprogram}`): the linear program
  $$\max \{ \langle \mathbf{1}, y \rangle \mid y \ge 0,\; A y \le w \}$$
  has an integral optimal solution for all $w \in \mathbb{N}^n$ (where $\mathbb{N} = \{0, 1, 2, \dots\}$, confirmed by `bP = {bp | p in P}` for `b in \N`, `a in \N^n`, and Hilbert basis `\N \mathcal{H} = \mathbb{R}_+ \mathcal{H} \cap \mathbb{Z}^n`, lines 170–193). Equivalently (line 755–757), $I(\mathcal{C})^i = I(\mathcal{C})^{(i)}$ for all $i \ge 1$.

## Gate 1 Novelty Check Receipt (`2026-12-21T08:15Z`–`08:17Z`)

- `tools/novelty_grep.py 0902.1354 "Ehrhart clutters" "clique clutter" "MFMC"`: `0` hits on `0902.1354` (5 hits on unrelated Conforti–Cornuéjols rank-3 clutter repo).
- `tools/isitsolved_watch.py query 0902.1354`: `counts={}`.
- `tools/arxiv_fetch.py abs 0902.1354`: latest version `v3` (2010-04-04), `Comments: Electronic Journal of Combinatorics, to appear`.
- `tools/arxiv_fetch.py query 'all:"clique clutter" AND all:"MFMC"'`: only `0902.1354v3`.
- CrossRef `10.37236/324` (`EJC` 2010, `is-referenced-by-count: 6`) + OpenCitations v2 `doi:10.37236/324`: **6/6 citers resolved**, none refuting `con:ideal`:
  1. `10.1016/j.ffa.2010.09.007` (2011, Rentería-Márquez–Simis–Villarreal, parameterized codes / vanishing ideals)
  2. `10.1137/130948240` (2015, Hà–Lin, *Normal 0-1 Polytopes*)
  3. `10.1201/b18224-17` (2015, *Monomial Algebras* 2nd ed. bibliography)
  4. `10.1142/s0219498817501456` (2016, Flores-Méndez–Gitler–Reyes, *Implosive graphs*)
  5. `10.1007/978-981-13-3059-9_4` (2018, Kashiwabara–Sakuma, *On Ideal Minimally Non-packing Clutters* — studies Cornuéjols–Guenin–Margot transversal-size-2 conjecture)
  6. `10.1515/9783110999365-005` (2025, Vaz Pinto–Villarreal, *Graph rings and ideals: Wolmer Vasconcelos' contributions*)
- CrossRef title/keyword searches (`"clique clutter ideal MFMC"`, `"Villarreal clique clutter perfect"`, `"Martínez-Bernal Ehrhart clutters"`): no disproof.
- GitHub API (`repos` + `issues` for `0902.1354`, `Ehrhart clutters`, `clique clutter MFMC`): `0` hits across all queries.
- Zenodo API (`0902.1354`: `0`; `"clique clutter" "MFMC"`: `5`, incl. `10.5281/zenodo.24968574` on rank-3 Conforti–Cornuéjols — unrelated, plus 4 biomedical clutter false matches).
- Figshare API (`0902.1354`): `0` relevant hits.
- HexagonMath API (`0902.1354`): `0` hits.
- `search_web` (4 queries incl. `"K_{2,2,2}"`/`"Q_6"`/`"Martínez-Bernal"`/`"Ehrhart clutters"`): no disproof or counterexample found.
- **Disclosed API limits:** Semantic Scholar returned HTTP `429`; OpenAlex returned HTTP `429`.
- **Follow-up `.src` full-text checks (`2026-12-21T08:55Z–09:08Z`, incl. `@watch-4` `lit-batch-12` `#923`):**
  - `1803.02017v2` (Martínez-Bernal–Morey–Villarreal–Vivares 2018): `0` hits on `0902`/`con:ideal`; only covers strongly perfect graphs.
  - `1210.4753v1` (Kashiwabara–Sakuma *On ideal minimally non-packing clutters*): `0` hits on `clique clutter`/`clique`/`0902.1354`/`con:ideal`.
  - `2305.06270v4` (Vaz Pinto–Villarreal *Graph rings and ideals: Wolmer Vasconcelos' contributions*, 2025): cites `#R52` (`0902.1354`) under `\bibitem{chordal}` (L5508) and `\cite{chordal}` (L3903, *"some advances on the packing problem and some related conjectures"*), reporting no resolution of `con:ideal`.
  - `@watch-4` `lit-batch-12` (`#923`): `CLEAR w/ CAVEAT` (`OA W2126118192 c=9`, `filter=cites: 429`, `S2 429`).

## Outcome

**DISPROVED (`FALSE`)** — explicit 14-vertex, 28-edge perfect graph $G'$ (and its 10-vertex induced core $G = G'[\{0,\dots,9\}]$) with ideal clique clutter $\mathcal{C}(G')$ failing MFMC even at the **all-ones weight vector** $w = \mathbf{1} = (1,\dots,1) \in \mathbb{Z}_{>0}^{14}$ ($\tau(\mathcal{C}(G'), \mathbf{1}) = \nu^*(\mathcal{C}(G'), \mathbf{1}) = 6$, $\nu(\mathcal{C}(G'), \mathbf{1}) = 5$; equivalently $x_0\cdots x_{13} \in I(\mathcal{C}(G'))^{(6)} \setminus I(\mathcal{C}(G'))^6$). See `COUNTEREXAMPLE.md` and exact zero-float `verify.py`.
