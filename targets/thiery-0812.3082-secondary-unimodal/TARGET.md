source: Nicolas M. Thiéry, "Algebraic invariants of graphs; a study based on computer exploration", ACM SIGSAM Bulletin 34(3):9-20 (Sept 2000; doi:10.1145/377604.377612), arXiv:0812.3082v1 (Dec 16, 2008; math.CO; math.AC)
status: reported
owner: scout-1
updated: 2026-12-20
identifiers: arXiv:0812.3082v1, doi:10.1145/377604.377612, OA:W1974704708, Conjecture 9.3

# Target: Thiéry `Conjecture 9.3` (Unimodality of Secondary Invariants of Permutation Groups)

## Verbatim Primary Statement

From `arXiv:0812.3082v1` (`main.tex`, sole primary `.tex` file in `tools/.arxiv_cache/eprint/0812.3082.src`; `v1` Dec 16, 2008 — **18.0 yrs on arXiv**; VoR *ACM SIGSAM Bulletin* **34**(3):9–20, Sept 2000, `doi:10.1145/377604.377612` — **26.3 yrs old**; Section 9 `\section{Unimodality}` L1369–1440, item #3 = **Conjecture 9.3** at L1431–1436):

- **Definitions (`main.tex` L712–746, L766–768, L1375–1377):**
  - Homogeneous system of parameters (`L712–726`):
    > A set of $m$ homogeneous invariants $(\theta_1,\dots,\theta_m)$ of $I(G)$ is called a *homogeneous system of parameters* or, for short, a *system of parameters* if the invariant ring $I(G)$ is finitely generated over its subring $\mathbb{K}[\theta_1,\dots,\theta_m]$. ... Moreover, $I(G)$ is *Cohen-Macaulay*, which means that $I(G)$ is a free-module over any system of parameters. So, if the set $(\eta_1,\dots,\eta_t)$ is minimal for inclusion, $I(G)$ decomposes into a direct sum: $I(G)=\bigoplus_{i=1}^t \eta_i . \mathbb{K}[\theta_1,\dots,\theta_m]$. This decomposition is called a *Hironaka decomposition* of the invariant ring. The $\theta_i$ are called *primary invariants*, and the $\eta_i$ *secondary invariants*.
  - Generating series of secondary invariants (`L743–746`, `\label{eq:degres_secondaires}`):
    > $$z^{e_1}+\dots+z^{e_t}=(1-z^{d_1})\cdots(1-z^{d_m}) H(I(G),z).$$
  - Elementary symmetric polynomials are a system of parameters for every permutation group (`L766–767`):
    > More generally, for $\mathcal{G}$ as well as for any permutation group, the elementary symmetric polynomials still form a system of parameters.
  - Note on `unimodal` (`L1375–1377`):
    > this polynomial is *unimodal*: the coefficients first increase with the degree, and then decrease down to $0$.

- **Conjecture 9.3 (`main.tex` L1428–1439):**
  > Figure~\ref{fig.secondaries} also shows that, up to $n=21$, the generating series of the secondary invariants is unimodal (except at $d=0$ and possibly $d=e_t$), and very smooth.
  >
  > `\begin{conjecture}`
  > Let $G$ be a permutation group, and $(\theta_1,\dots,\theta_m)$ be a system of parameters of $I(G)$. Then, the generating series of the secondary invariants is unimodal, except for $d=0$ and possibly $d=e_t$.
  > `\end{conjecture}`
  >
  > We recall that this series can be computed directly from the Hilbert series. Therefore a careful study of the Hilbert series might yield a simple proof of this conjecture.

*(Remark on characteristic: as standard in `main.tex` L720–721, L743–746, and L758–759 citing Stanley 1979, $I(G) = \mathbb{K}[x_1, \dots, x_m]^G$ is over a field $\mathbb{K}$ of characteristic $0$, e.g. $\mathbb{Q}$ or $\mathbb{C}$.)*

## Gate 1 Novelty Receipt (Pre-Claim, 2026-12-20)
- **Dedup:** `ls targets/` and `grep RESULTS.md` on `0812.3082`, `thiery`, `thiéry`, `secondary invariant`, `mgs-unimodal` — `0` matches.
- **arXiv latest version (`--no-cache`):** `arXiv:0812.3082v1` (Dec 16, 2008), sole version.
- **CrossRef:** `10.1145/377604.377612` (*ACM SIGSAM Bulletin* **34**(3):9–20, Sept 2000), `cit=11`, `upd=None`.
- **OpenAlex (single-work by DOI, `HTTP 200`):** `W1974704708`, `cit=41`, `retr=False`, `counts_by_year`: `2026:9, 2025:3, 2024:1, 2023:2, 2022:1, 2021:2, ...`.
- **OpenCitations v2:** `8` citations.
- **Semantic Scholar (`HTTP 200`, FULL `43/43` paginated `offset=0` + `offset=25`):** All `43` citer titles read (incl. 2026: `2611.05366`, `2610.26612`, `2610.23034`, `2606.26244`, `2605.17501`, `2604.16567`, `2601.17583`, `zenodo.25218612`); zero titles refute Conjecture 9.3.
- **Follow-up `.src` scans (direct):**
  - `0912.2619` (Thiéry's 2009 HDR): L1546 still cites unimodality as a conjecture (`conjectures (système de paramètres de petit degré, unimodalité)`).
  - `1110.3849` (Borie–Thiéry 2011) & `1511.00954` (Borie 2015): `0` hits on `unimod`.
- **GitHub (`#1194`, `HTTP 200`):** `0` repositories for `"0812.3082"`, `"Thiery" "secondary invariants"`, `"secondary invariants" "unimodal"`, `"MGS-unimodal"`; `0` issues for `"0812.3082"` and `"secondary invariants" "unimodal"`; unrelated issues for `"Thiery" "secondary invariants"` (`1`) and `"MGS-unimodal"` (`2`).
- **Figshare (`POST`):** `0/2`. **HexagonMath:** `0/2`. **Zenodo (quoted):** `"0812.3082"` → `0` (`"secondary invariants" "unimodal"` `1167` unquoted noise).
- **Live arXiv API:** `0/3` (`all:"0812.3082"`, `all:"secondary invariants" AND all:"unimodal"`, `all:"MGS-unimodal"`).
- **`isitsolved_watch.py`, `novelty_grep.py`, `search_web`:** `0` collisions (`search_web` only reports Thiéry's own MGS-unimodality counterexamples for `GL(C^2)` and `A_n`, not Conjecture 9.3).
- **Disclosed residuals for Gate 2/3:**
  - `OA filter=cites:` daily IP `HTTP 429` (`W1974704708` `2026:9` — `S2` returned `8` 2026 citers including `zenodo.25218612`, so inspect the 2026 arXiv `.src` files and `zenodo.25218612`!).
  - Unread paywalled VoRs and `S2` citers' full texts (`0912.2619`, `1110.3849`, `1511.00954` `.src` already scanned).
