# Pre-Draft Gate 2 Novelty & Definition Check — `walega-time2017.22-hs-horn-expressiveness`

- **Checker:** `watch-3` (independent pre-draft Gate 2 check; excluded from Gate 3 on this target)
- **UTC timestamp:** `2027-01-02T01:11:44Z`
- **Verdict:** **`G2_PASS`** (`def_ok=True`; no `targets/` directory created)
- **OpenAlex credits:** `oa_cr=1`, `oa_rem=685` (`1` free single-DOI lookup `cu=0` + `1` billed `filter=cites:W2759505932&include_xpac=true&per-page=200`, `cu=1`)
- **Paper:** Przemysław Andrzej Wałęga, *"On Expressiveness of Halpern-Shoham Logic and its Horn Fragments"*, *24th International Symposium on Temporal Representation and Reasoning (TIME 2017)*, LIPIcs vol. **90**, pp. `22:1–22:18` (`18` pp.), `doi:10.4230/LIPIcs.TIME.2017.22`.
- **VoR PDF:** `scratch/b37/vor/time-2017-22-hs-horn-expressiveness.pdf` (`648,506` B, SHA-256 `7ec073104ba524c3fd599b8dd150a865f135bc2b70e420418e0cf35d9c44b630`). Pages 1, 2, 4, 6, and 7 visually inspected as images.
- **License:** VoR p. 1 footer prints `Creative Commons License CC-BY` (no version digit); DataCite lists `cc by 3.0` (`https://creativecommons.org/licenses/by/3.0/legalcode`).

## 1. Exact Definition & Question Check (`def_ok=True`)

- **Verbatim open question (VoR p. 22:2, §1 & Table 1):**
  > "Moreover, we show that under reflexive semantics (Non-S) is definable but it is an open question if (Dis), (Den), and (S) are definable or not – see Table 1."
- **Ambient class (VoR p. 22:6, §3 *Defining Semantics*, & p. 22:7, Theorem 3):** *"A formula $\varphi$ defines a semantics `Sem` if the following are equivalent: $\varphi$ is true in a frame $\mathbb{D}$; $\mathbb{D}$ satisfies the conditions imposed by `Sem`."* Theorem 3 (`[E]p \to \langle A \rangle p` defines `(Non-S)`) quantifies over **all** reflexive HS frames (`\le`) — both strict and non-strict, both discrete and dense. Thus the §3 question asks about **unrestricted** definability over all reflexive HS frames, not `(\le, S)`-relativized definability.
- **Reflexive Allen relations (VoR p. 22:4):** Replacing every `<` with `\le` yields, for $[x, y], [x', y'] \in I(\mathbb{D})$: $\mathrm{rel}_{\overline{L}}$ ($y' \le x$), $\mathrm{rel}_{\overline{A}}$ ($x' \le y', y' = x$), $\mathrm{rel}_{\overline{O}}$ ($x' \le x \le y' \le y$), $\mathrm{rel}_B$ ($x = x', y' \le y$), $\mathrm{rel}_D$ ($x \le x', y' \le y$), $\mathrm{rel}_E$ ($x \le x', y = y'$), $\mathrm{rel}_O$ ($x \le x' \le y \le y'$), $\mathrm{rel}_A$ ($y = x', x' \le y'$), $\mathrm{rel}_L$ ($y \le x'$), $\mathrm{rel}_{\overline{E}}$ ($x' \le x, y = y'$), $\mathrm{rel}_{\overline{D}}$ ($x' \le x, y \le y'$), $\mathrm{rel}_{\overline{B}}$ ($x = x', y \le y'$), plus `[U]` (total relation on $I(\mathbb{D})$).
  - **Printed typo noted on VoR p. 22:4:** The text line for $\mathrm{rel}_E$ prints $x' < x, y = y'$ instead of $x < x', y = y'$; the accompanying diagram on p. 22:4 and the proof of Theorem 3 on p. 22:7 (which invokes $[x, y] \,\mathrm{rel}_E\, [y, y]$) confirm $\mathrm{rel}_E$ is $x \le x', y = y'$ under reflexive semantics.
- **Semantic classes (VoR p. 22:4):** `(Dis)`: every $x \in D$ has an immediate `<`-successor and immediate `<`-predecessor; `(Den)`: for $x < y$ there exists $z$ with $x < z < y$; `(S)`: $I(\mathbb{D}) = \{[x, y] : x < y\}$; `(Non-S)`: $I(\mathbb{D}) = \{[x, y] : x \le y\}$.
- **Verification of $f_1 : I^-(\mathbb{Z} \times_{\mathrm{lex}} \mathbb{Q}) \twoheadrightarrow I^+(\mathbb{Z})$, $[(m,q),(n,r)] \mapsto [m,n]$:**
  - Well-defined (`(m,q) < (n,r) \implies m \le n`), surjective (`[m,m] = f_1([(m,0),(m,1)])`, `[m,n] = f_1([(m,0),(n,0)])` for $m < n$), and Forth holds for all 12 reflexive relations and `[U]` because projection onto $\mathbb{Z}$ preserves `\le` and `=`.
  - **Back verified across all 12 reflexive relations incl. punctual $[m', m']$ and endpoint coincidences:**
    - `B` ($x=x', y'\le y$): $m'=m$; pick $r'=0$ ($m<n'<n$), $r'=r$ ($m<n'=n$), $r'=q+1$ ($m=n'<n$), or $r'=r$ ($m=n'=n$, where $q<r$).
    - `E` ($x\le x', y=y'$): symmetric ($q'=0, q, r-1, q$).
    - `D` ($x\le x', y'\le y$): if $m'<n'$, pick $q'=q$ if $m'=m$ else $0$, $r'=r$ if $n'=n$ else $0$; if $m'=n'$, pick $(0,1)$ ($m<m'<n$), $(q,q+1)$ ($m=m'<n$), $(r-1,r)$ ($m<m'=n$), or $(q,r)$ ($m=m'=n$).
    - `\overline{B}`, `\overline{E}`, `\overline{D}`: match equal endpoints to $q$ or $r$ and set free endpoints to $0$ (strict inequalities automatic from $(m,q)<(n,r)$).
    - `A`, `\overline{A}`: $(m',q')=(n,r)$ with $r'=r+1$ if $n'=n$ else $0$; symmetric for `\overline{A}`.
    - `L`, `\overline{L}`: $q'=r$ if $m'=n$ else $0$, $r'=q'+1$ if $n'=m'$ else $0$; symmetric for `\overline{L}`.
    - `O` ($x\le x'\le y\le y'$): for $m < m' = n' = n$, pick $q'=r-1, r'=r$ (so $(m,q) < (n,r-1) < (n,r) = (n,r)$); for $m'=m=n$, pick $(q,r)$ if $n'=n$ else $(q,0)$; otherwise pick $q'=q$ if $m'=m$, $0$ if $m<m'<n$, or $r$ if $m<m'=n$, and $r'=r$ if $n'=n$ else $0$ (all satisfy $(m',q') < (n',r')$).
    - `\overline{O}` ($x'\le x\le y'\le y$): symmetric (for $m'=n'=m<n$, pick $q'=q, r'=q+1$).
  - Domain satisfies `(S)` and `(Den)`; codomain violates both `(S)` and `(Den)` (and both orders are infinite without endpoints).
- **Verification of $f_2 : I^+(\mathbb{Z}) \twoheadrightarrow I^+(\mathbb{N})$, $[x,y] \mapsto [\max(0,x), \max(0,y)]$:**
  - Well-defined, surjective, Forth immediate, and Back holds for all 12 reflexive relations and `[U]` because each fiber is either the downward-closed convex set $(-\infty, 0]$ (over $0$) or a singleton $\{k\}$ (over $k > 0$); clamping any endpoint inside $(-\infty, 0]$ preserves any required equalities and inequalities. Domain satisfies `(Dis)` and `(Non-S)`; codomain violates `(Dis)` at $0$.
- **Draft framing caveat:** Keep explicit that `f_1` leaves `(\le, S)` and `f_2` stays inside `(\le, Non-S)`; do **not** claim `(Dis)` or `(Den)` relativized strictly to `(\le, S)` unless proved separately. (Note `I^+(\mathbb{Q}) \twoheadrightarrow I^+(\mathbb{Z})` via `floor` covers `(Den)` relativized to `(\le, Non-S)`.)

## 2. Novelty, Citation, Author & Dedup Audit (`2017–2027` + Pre-2017)

- **OpenAlex (`W2759505932`, `cited_by_count=1`, `oa_cr=1`, `oa_rem=685`):** Single citer retrieved:
  1. `W4285009574` — P. A. Wałęga, *"Computational complexity of hybrid interval temporal logics"*, *Ann. Pure Appl. Logic* **174**(1):`103165` (Jan 2023; `doi:10.1016/j.apal.2022.103165`). Abstract/summary checked via web: focuses on complexity of hybridized HS Horn fragments (nominals and satisfaction operators), not frame definability of `(S)`, `(Den)`, `(Dis)` under reflexive semantics; paywalled PDF not fetched (residual).
- **DataCite (`10.4230/LIPIcs.TIME.2017.22`):** `citationCount=0`, `rightsIdentifier='cc by 3.0'`.
- **OpenCitations v2 (`doi:10.4230/LIPIcs.TIME.2017.22`):** `0` citations.
- **Semantic Scholar (`DOI:10.4230/LIPIcs.TIME.2017.22`):** `citationCount=2`, `2/2` returned:
  1. P. A. Wałęga, *"Computational Complexity of a Core Fragment of Halpern-Shoham Logic"*, *LIPIcs.TIME.2018.23* (`10.4230/LIPIcs.TIME.2018.23`). Full Dagstuhl PDF downloaded (`544,877` B) and `zlib`-scanned (`181,081` chars): `definab=0`, `reflexive=0`, `p-morphism=0`.
  2. D. Kernberger, *"Hybrid Branching-Time Logics"*, PhD thesis, Univ. Kassel, 2019 (`10.17170/KOBRA-20191209834`). DNS lookup failed (not bypassed); web summary confirms hybrid branching-time logics (`HCTL`), not reflexive HS frame definability.
- **CrossRef (`10.4230/LIPIcs.TIME.2017.22`):** `HTTP 429` (not retried; residual).
- **HAL, Zenodo, arXiv API & `eulersolve.org`:**
  - HAL: `Walega Halpern-Shoham` (`0`), `10.4230/LIPIcs.TIME.2017.22` (`6` unrelated numeric hits).
  - Zenodo: `Walega Halpern Shoham` (`10` unrelated); `LIPIcs.TIME.2017.22` connection refused (residual).
  - arXiv (`tools/arxiv_fetch.py`): `au:Walega AND "Halpern-Shoham"` (`0`, no arXiv preprint exists for TIME 2017.22); `au:Walega AND interval` (`0`); `all:"Horn" AND all:"Halpern-Shoham"` (`1`: `arXiv:1604.03515v5`, Bresolin–Kurucz–Muñoz-Velasco–Ryzhikov–Sciavicco–Zakharyaschev, *ACM TOCL* **18**(3):22, 2017, ref `[8]` in Wałęga 2017). `HS-TOCL.tex` scanned: `p-morphism` used solely for undecidability grid reductions, `definab=1` unrelated diagonal comment; does not address `(S)/(Den)/(Dis)` frame definability.
  - `eulersolve.org`: connection refused (`Errno 61`, residual).
- **Repo dedup & `isitsolved_watch.py`:** `targets/` (`0` hits), `RESULTS.md` (`0` hits), `../open-conjectures` (`0` hits), `novelty_grep.py` (`0` hits for `walega|TIME.2017.22|TIME 2017`), `isitsolved_watch.py` (`0` hits for `Halpern-Shoham` and `Walega`).
- **Web searches (`8` queries, `2017–2027` + pre-2017):** Checked Wałęga PhD thesis (Univ. of Warsaw), Wałęga *APAL* 2023, Bresolin/Muñoz-Velasco/Sciavicco/Montanari, Venema/Goranko reflexive/non-strict HS definability, and reflexive HS `p-morphism` — `0` resolutions surfaced.

## 3. Explicit Residuals

- **Paywalled / unreachable sources:** `W4285009574` (*APAL* **174**(1):`103165`, ScienceDirect, abstract/summary only); D. Kernberger (2019) KOBRA thesis (DNS fail, web summary only); CrossRef `HTTP 429` (not retried); Zenodo `LIPIcs.TIME.2017.22` and `eulersolve.org` returned `Errno 61` connection refused.
- **Unchecked full text of Wałęga's Univ. of Warsaw PhD thesis:** Only web summary checked (no public direct PDF surfaced).
- **Scope reminder:** `(\le, S)`-relativized definability of `(Dis)` and `(Den)` is not settled by `f_1`/`f_2` and must be disclosed if not separately proved in the draft.
